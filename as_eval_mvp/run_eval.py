#!/usr/bin/env python3
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import pty
import select
import shlex
import time
import zipfile
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parent
REPORTS_DIR = ROOT / "reports"
ARTIFACTS_DIR = ROOT / "artifacts"
LOGS_DIR = ROOT / "logs"


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def load_case(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def ensure_dirs() -> None:
    for path in (REPORTS_DIR, ARTIFACTS_DIR, LOGS_DIR):
        path.mkdir(parents=True, exist_ok=True)


def shell_join(parts: list[str]) -> str:
    return " ".join(shlex.quote(part) for part in parts)


def run_interactive(cmd: list[str], password: str | None, timeout_sec: int) -> dict[str, Any]:
    pid, master_fd = pty.fork()
    if pid == 0:
        os.execvp(cmd[0], cmd)

    chunks: list[bytes] = []
    sent_password = False
    sent_yes = False
    start = time.time()

    try:
        while True:
            if time.time() - start > timeout_sec:
                try:
                    os.kill(pid, 9)
                except OSError:
                    pass
                return {
                    "returncode": 124,
                    "stdout": b"".join(chunks).decode("utf-8", errors="replace"),
                    "timed_out": True,
                    "cmd": shell_join(cmd),
                }

            ready, _, _ = select.select([master_fd], [], [], 0.2)
            if not ready:
                child_done, status = os.waitpid(pid, os.WNOHANG)
                if child_done == pid:
                    return {
                        "returncode": os.waitstatus_to_exitcode(status),
                        "stdout": b"".join(chunks).decode("utf-8", errors="replace"),
                        "timed_out": False,
                        "cmd": shell_join(cmd),
                    }
                continue

            try:
                data = os.read(master_fd, 4096)
            except OSError:
                data = b""
            if not data:
                break
            chunks.append(data)
            text = b"".join(chunks).decode("utf-8", errors="replace").lower()

            if (
                password
                and not sent_password
                and ("password:" in text or "password for " in text)
            ):
                os.write(master_fd, (password + "\n").encode("utf-8"))
                sent_password = True

            if not sent_yes and "yes/no" in text:
                os.write(master_fd, b"yes\n")
                sent_yes = True

        _, status = os.waitpid(pid, 0)
        return {
            "returncode": os.waitstatus_to_exitcode(status),
            "stdout": b"".join(chunks).decode("utf-8", errors="replace"),
            "timed_out": False,
            "cmd": shell_join(cmd),
        }
    finally:
        try:
            os.close(master_fd)
        except OSError:
            pass


def build_ssh_base(host: str, port: int, user: str) -> list[str]:
    return [
        "ssh",
        "-tt",
        "-p",
        str(port),
        "-o",
        "StrictHostKeyChecking=accept-new",
        "-o",
        "PreferredAuthentications=password",
        "-o",
        "PubkeyAuthentication=no",
        f"{user}@{host}",
    ]


def build_scp_base(host: str, port: int, user: str) -> list[str]:
    return [
        "scp",
        "-P",
        str(port),
        "-o",
        "StrictHostKeyChecking=accept-new",
        "-o",
        "PreferredAuthentications=password",
        "-o",
        "PubkeyAuthentication=no",
    ]


def count_pptx_slides(path: Path) -> int:
    with zipfile.ZipFile(path) as zf:
        xml = zf.read("ppt/presentation.xml")
    root = ET.fromstring(xml)
    ns = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main"}
    slide_ids = root.find("p:sldIdLst", ns)
    if slide_ids is None:
        return 0
    return len(slide_ids.findall("p:sldId", ns))


def extract_pptx_text(path: Path) -> str:
    texts: list[str] = []
    with zipfile.ZipFile(path) as zf:
        slide_names = sorted(
            name
            for name in zf.namelist()
            if name.startswith("ppt/slides/slide") and name.endswith(".xml")
        )
        for name in slide_names:
            root = ET.fromstring(zf.read(name))
            for elem in root.iter():
                if elem.tag.endswith("}t") and elem.text:
                    texts.append(elem.text.strip())
    return "\n".join(part for part in texts if part)


def load_json_artifact(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def get_json_path(data: Any, path: str) -> tuple[bool, Any]:
    current = data
    if not path:
        return True, current

    for part in path.split("."):
        if isinstance(current, dict):
            if part not in current:
                return False, None
            current = current[part]
            continue

        if isinstance(current, list):
            try:
                index = int(part)
            except ValueError:
                return False, None
            if index < 0 or index >= len(current):
                return False, None
            current = current[index]
            continue

        return False, None

    return True, current


def run_checks(case: dict[str, Any], artifact_path: Path | None, run_seconds: float) -> dict[str, Any]:
    checks = case.get("checks", {})
    results: list[dict[str, Any]] = []

    def add_result(name: str, passed: bool, detail: str) -> None:
        results.append({"name": name, "passed": passed, "detail": detail})

    max_duration = checks.get("max_duration_sec")
    if max_duration is not None:
        add_result(
            "max_duration_sec",
            run_seconds <= max_duration,
            f"actual={run_seconds:.1f}s limit={max_duration}s",
        )

    if artifact_path is None:
        add_result("artifact_exists", False, "artifact was not pulled")
        return {"passed": False, "results": results}

    add_result("artifact_exists", artifact_path.exists(), str(artifact_path))
    if artifact_path.exists():
        size = artifact_path.stat().st_size
        min_size = checks.get("min_size_bytes")
        if min_size is not None:
            add_result("min_size_bytes", size >= min_size, f"actual={size} min={min_size}")

        ext = checks.get("extension")
        if ext:
            add_result("extension", artifact_path.suffix.lower() == ext.lower(), artifact_path.suffix)

        if artifact_path.suffix.lower() == ".pptx":
            try:
                slide_count = count_pptx_slides(artifact_path)
                add_result("pptx_parse", True, f"slides={slide_count}")

                min_slides = checks.get("pptx_min_slides")
                if min_slides is not None:
                    add_result("pptx_min_slides", slide_count >= min_slides, f"actual={slide_count} min={min_slides}")

                max_slides = checks.get("pptx_max_slides")
                if max_slides is not None:
                    add_result("pptx_max_slides", slide_count <= max_slides, f"actual={slide_count} max={max_slides}")

                keywords = checks.get("required_keywords", [])
                if keywords:
                    text = extract_pptx_text(artifact_path)
                    missing = [kw for kw in keywords if kw not in text]
                    add_result(
                        "required_keywords",
                        not missing,
                        "missing=" + (", ".join(missing) if missing else "none"),
                    )
            except Exception as exc:  # noqa: BLE001
                add_result("pptx_parse", False, f"{type(exc).__name__}: {exc}")

        if artifact_path.suffix.lower() == ".json":
            try:
                data = load_json_artifact(artifact_path)
                serialized = json.dumps(data, ensure_ascii=False)
                add_result("json_parse", True, f"type={type(data).__name__}")

                required_paths = checks.get("json_required_paths", [])
                for path in required_paths:
                    exists, value = get_json_path(data, path)
                    detail = f"path={path}"
                    if exists:
                        detail += f" value_type={type(value).__name__}"
                    add_result(f"json_required_path:{path}", exists, detail)

                equals_map = checks.get("json_equals", {})
                for path, expected in equals_map.items():
                    exists, actual = get_json_path(data, path)
                    passed = exists and actual == expected
                    add_result(
                        f"json_equals:{path}",
                        passed,
                        f"actual={actual!r} expected={expected!r}" if exists else f"path={path} missing",
                    )

                in_map = checks.get("json_in", {})
                for path, allowed in in_map.items():
                    exists, actual = get_json_path(data, path)
                    passed = exists and actual in allowed
                    add_result(
                        f"json_in:{path}",
                        passed,
                        f"actual={actual!r} allowed={allowed!r}" if exists else f"path={path} missing",
                    )

                min_map = checks.get("json_number_min", {})
                for path, expected_min in min_map.items():
                    exists, actual = get_json_path(data, path)
                    passed = exists and isinstance(actual, (int, float)) and actual >= expected_min
                    add_result(
                        f"json_number_min:{path}",
                        passed,
                        (
                            f"actual={actual!r} min={expected_min!r}"
                            if exists else f"path={path} missing"
                        ),
                    )

                max_map = checks.get("json_number_max", {})
                for path, expected_max in max_map.items():
                    exists, actual = get_json_path(data, path)
                    passed = exists and isinstance(actual, (int, float)) and actual <= expected_max
                    add_result(
                        f"json_number_max:{path}",
                        passed,
                        (
                            f"actual={actual!r} max={expected_max!r}"
                            if exists else f"path={path} missing"
                        ),
                    )

                length_map = checks.get("json_array_min_length", {})
                for path, expected_min_len in length_map.items():
                    exists, actual = get_json_path(data, path)
                    passed = exists and isinstance(actual, list) and len(actual) >= expected_min_len
                    add_result(
                        f"json_array_min_length:{path}",
                        passed,
                        (
                            f"actual={len(actual) if isinstance(actual, list) else actual!r} min={expected_min_len!r}"
                            if exists else f"path={path} missing"
                        ),
                    )

                contains_map = checks.get("json_string_contains", {})
                for path, needle in contains_map.items():
                    exists, actual = get_json_path(data, path)
                    passed = exists and isinstance(actual, str) and needle in actual
                    add_result(
                        f"json_string_contains:{path}",
                        passed,
                        (
                            f"needle={needle!r} actual={actual!r}"
                            if exists else f"path={path} missing"
                        ),
                    )

                keywords = checks.get("required_keywords", [])
                if keywords:
                    missing = [kw for kw in keywords if kw not in serialized]
                    add_result(
                        "required_keywords",
                        not missing,
                        "missing=" + (", ".join(missing) if missing else "none"),
                    )
            except Exception as exc:  # noqa: BLE001
                add_result("json_parse", False, f"{type(exc).__name__}: {exc}")

    passed = all(item["passed"] for item in results)
    return {"passed": passed, "results": results}


def render_html(report: dict[str, Any]) -> str:
    rows = []
    for item in report["checks"]["results"]:
        status = "PASS" if item["passed"] else "FAIL"
        color = "#0f9d58" if item["passed"] else "#d93025"
        rows.append(
            "<tr>"
            f"<td>{html.escape(item['name'])}</td>"
            f"<td style='color:{color};font-weight:700'>{status}</td>"
            f"<td>{html.escape(item['detail'])}</td>"
            "</tr>"
        )

    logs = html.escape(report["logs"]["combined_output"][-8000:])
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{html.escape(report['case_id'])}</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; margin: 24px; color: #0f172a; }}
    .ok {{ color: #0f9d58; }}
    .bad {{ color: #d93025; }}
    table {{ border-collapse: collapse; width: 100%; margin-top: 16px; }}
    th, td {{ border: 1px solid #cbd5e1; padding: 8px; text-align: left; vertical-align: top; }}
    th {{ background: #f8fafc; }}
    pre {{ background: #0f172a; color: #e2e8f0; padding: 16px; overflow: auto; white-space: pre-wrap; }}
  </style>
</head>
<body>
  <h1>{html.escape(report['case_id'])}</h1>
  <p>Status:
    <span class="{'ok' if report['status'] == 'passed' else 'bad'}">{html.escape(report['status'])}</span>
  </p>
  <p>Duration: {report['duration_sec']:.1f}s</p>
  <p>Artifact: {html.escape(report['artifact'].get('local_path') or 'none')}</p>
  <table>
    <thead>
      <tr><th>Check</th><th>Result</th><th>Detail</th></tr>
    </thead>
    <tbody>
      {''.join(rows)}
    </tbody>
  </table>
  <h2>Command Output</h2>
  <pre>{logs}</pre>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a minimal evaluation case against AIStation.")
    parser.add_argument("--case", required=True, help="Path to case json")
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", type=int, default=22)
    parser.add_argument("--user", required=True)
    parser.add_argument("--password-env", default="AS_PASSWORD")
    args = parser.parse_args()

    ensure_dirs()
    case_path = Path(args.case).resolve()
    case = load_case(case_path)
    run_id = f"{case['case_id']}_{utc_now()}"
    password = os.environ.get(args.password_env)

    started = time.time()
    remote_cmd = build_ssh_base(args.host, args.port, args.user) + [case["remote_command"]]
    exec_result = run_interactive(remote_cmd, password=password, timeout_sec=case.get("timeout_sec", 900))
    combined_output = exec_result["stdout"]

    artifact_cfg = case.get("artifact", {})
    artifact_path: Path | None = None
    scp_result: dict[str, Any] | None = None
    if exec_result["returncode"] == 0 and artifact_cfg:
        filename = artifact_cfg.get("local_name") or Path(artifact_cfg["remote_path"]).name
        artifact_path = ARTIFACTS_DIR / f"{run_id}_{filename}"
        scp_cmd = build_scp_base(args.host, args.port, args.user) + [
            f"{args.user}@{args.host}:{artifact_cfg['remote_path']}",
            str(artifact_path),
        ]
        scp_result = run_interactive(scp_cmd, password=password, timeout_sec=case.get("timeout_sec", 900))
        combined_output += "\n\n=== SCP ===\n" + scp_result["stdout"]
        if scp_result["returncode"] != 0 and artifact_path.exists():
            artifact_path.unlink()
            artifact_path = None

    duration = time.time() - started
    checks = run_checks(case, artifact_path, duration)

    status = "passed"
    if exec_result["returncode"] != 0:
        status = "failed"
    elif scp_result and scp_result["returncode"] != 0:
        status = "failed"
    elif not checks["passed"]:
        status = "failed"

    report = {
        "case_id": case["case_id"],
        "description": case.get("description", ""),
        "run_id": run_id,
        "status": status,
        "duration_sec": duration,
        "target": {
            "host": args.host,
            "port": args.port,
            "user": args.user,
        },
        "command": {
            "remote_command": case["remote_command"],
            "ssh_cmd": exec_result["cmd"],
            "scp_cmd": scp_result["cmd"] if scp_result else None,
        },
        "artifact": {
            "remote_path": artifact_cfg.get("remote_path"),
            "local_path": str(artifact_path) if artifact_path else None,
        },
        "checks": checks,
        "logs": {
            "combined_output": combined_output,
        },
    }

    log_path = LOGS_DIR / f"{run_id}.log"
    json_path = REPORTS_DIR / f"{run_id}.json"
    html_path = REPORTS_DIR / f"{run_id}.html"
    log_path.write_text(combined_output, encoding="utf-8")
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    html_path.write_text(render_html(report), encoding="utf-8")

    summary = {
        "run_id": run_id,
        "status": status,
        "json_report": str(json_path),
        "html_report": str(html_path),
        "artifact": str(artifact_path) if artifact_path else None,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if status == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
