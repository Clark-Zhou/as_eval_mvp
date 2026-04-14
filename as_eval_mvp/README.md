# AI Station Research And Eval MVP

这是一个最小可用版本，用来同时承载两类工作：

- 从使用者视角沉淀 `profile -> workflow -> scenario`
- 把稳定场景转成可重复执行的自动化回归

当前自动化部分可以：

- 自动 SSH 到 AIStation
- 自动执行远端任务
- 自动把产物拉回本地
- 自动做基础规则检查
- 自动生成 `json/html/log` 报告

## AS 是什么

`AI Station` (`AS`) 不是一个简单的 SaaS agent。

它是一个独立的硬件 AI 电脑，可以：

- 独立运行
- 独立使用浏览器
- 连接外部服务
- 在不依赖用户宿主机的前提下执行任务

你可以把这个项目理解成：我们在研究“什么样的用户，会愿意把哪些重复、脆弱、不能老出错的工作交给 AS”，然后再把这些工作变成可以重复测试的能力。

## 这个目录里的东西分别是什么

这个目录不是单一用途，它包含两条链路：

1. 研究链路
   - `profiles/`: 我们服务的是谁
   - `workflows/`: 这个人一天/一周怎么工作
   - `scenarios/`: 在他的工作流里，哪些任务适合让 AS 介入

2. 评测链路
   - `cases/`: 把稳定场景变成可执行测试
   - `run_eval.py`: 执行远程任务、拉回产物、做规则检查
   - `artifacts/`, `logs/`, `reports/`: 保存每次运行结果

一句话概括：

- `profiles/` 决定我们为谁做
- `workflows/` 决定他们怎么活
- `scenarios/` 决定先做什么
- `cases/` 决定怎么验证做得行不行

## 目录

- `profiles/`: 用户画像
- `workflows/`: 用户工作流
- `scenarios/`: 从工作流抽出的可解决场景
- `cases/`: 测试用例定义
- `artifacts/`: 拉回本地的产物
- `logs/`: 原始命令输出
- `reports/`: 结构化测试报告
- `run_eval.py`: 入口脚本

推荐研究路径：

1. 先定义一个真实可感的 `profile`
2. 再写这个人的 `workflow`
3. 从 workflow 中找高重复、低风险、高摩擦的 `scenario`
4. 把稳定 scenario 转成 `cases/*.json`

## 如果要切换到另一个 AI Session

可以，而且应该能很快接上。

一个新的 session 只要先读下面几个文件，通常就能明白我们在做什么，并继续同样的工作方式：

1. [AGENT.md](/Users/a0000/vm-agent-control/as_eval_mvp/AGENT.md)
2. [README.md](/Users/a0000/vm-agent-control/as_eval_mvp/README.md)
3. [profile_scenario_matrix.md](/Users/a0000/vm-agent-control/as_eval_mvp/scenarios/profile_scenario_matrix.md)
4. 任意一组完整样例：
   - [us_austin_solo_saas_founder.md](/Users/a0000/vm-agent-control/as_eval_mvp/profiles/us_austin_solo_saas_founder.md)
   - [us_austin_solo_saas_founder_day.md](/Users/a0000/vm-agent-control/as_eval_mvp/workflows/us_austin_solo_saas_founder_day.md)
   - [route_na_traffic_smoke.json](/Users/a0000/vm-agent-control/as_eval_mvp/cases/route_na_traffic_smoke.json)

这几份文件合起来足以说明：

- 产品定义
- 研究目标
- 目录结构
- 从画像到测试的转换方式
- 当前已经有哪些画像、工作流和候选场景

## Case 格式

示例见 `cases/ppt_techstyle_smoke.json`：

```json
{
  "case_id": "ppt_techstyle_smoke",
  "timeout_sec": 300,
  "remote_command": "python3 /home/operator/make_claude_codex_techstyle_ppt.py",
  "artifact": {
    "remote_path": "/home/operator/output.pptx",
    "local_name": "output.pptx"
  },
  "checks": {
    "max_duration_sec": 300,
    "extension": ".pptx",
    "min_size_bytes": 15000,
    "pptx_min_slides": 8,
    "pptx_max_slides": 12,
    "required_keywords": ["Claude Code", "Codex"]
  }
}
```

现在也支持把远端产物定义为结构化 `json`，适合评测路线规划、日程规划、检索汇总这类 agent 能力。

路线规划类 case 示例见 `cases/route_na_traffic_smoke.json`，推荐让远端 agent 输出类似结构：

```json
{
  "request": {
    "origin": "Seattle, WA",
    "destination": "Bellevue, WA",
    "region": "north_america"
  },
  "result": {
    "summary": {
      "recommended_route": "I-90 E",
      "eta_minutes": 24,
      "distance_km": 18.4,
      "traffic_level": "moderate"
    },
    "routes": [
      {
        "name": "I-90 E",
        "duration_minutes": 24,
        "traffic_notes": "Downtown approach is slower than normal."
      }
    ]
  }
}
```

可用的 JSON 检查项：

- `json_required_paths`: 路径必须存在，支持 `a.b.0.c`
- `json_equals`: 路径值必须等于预期值
- `json_in`: 路径值必须落在候选集合里
- `json_number_min`: 数值下限
- `json_number_max`: 数值上限
- `json_array_min_length`: 数组最小长度
- `json_string_contains`: 字符串必须包含指定片段
- `required_keywords`: 在 JSON 序列化全文里查关键字

## 用法

先把密码放进环境变量：

```bash
export AS_PASSWORD='your-password'
```

执行样例：

```bash
python3 /Users/a0000/vm-agent-control/as_eval_mvp/run_eval.py \
  --case /Users/a0000/vm-agent-control/as_eval_mvp/cases/ppt_techstyle_smoke.json \
  --host 64.186.239.101 \
  --port 22033 \
  --user operator
```

成功后会输出本次 `run_id`，并生成：

- `reports/<run_id>.json`
- `reports/<run_id>.html`
- `logs/<run_id>.log`
- `artifacts/<run_id>_xxx.<ext>`

## 当前 MVP 的边界

- 只做规则型检查，不做 LLM 裁判
- 当前内置了 `.pptx` 和 `.json` 的基础解析
- SSH/SCP 依赖密码或已配置好的免密登录
- 适合先做 smoke test / regression test
- 研究层目前以 markdown 文档为主，还没有自动评分或优先级排序

## 下一步建议

下一版可以继续加：

- 批量跑整个 `cases/`
- LLM 裁判打分
- 自动聚合失败原因
- 自动输出 issue 模板
- 支持文档、图片、代码仓库等更多产物类型
