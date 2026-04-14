from __future__ import annotations

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import html


OUT = Path("/Users/a0000/shared-folder/泰国旅行规划_核验中文版.xlsx")


SHEETS = [
    (
        "1_航班信息",
        [
            ["航段", "日期", "星期", "航班号", "航空公司", "出发机场", "出发时间", "到达机场", "到达时间", "飞行时长", "预算/两人", "核验说明"],
            ["香港→曼谷", "2026-07-10", "周五", "UO700", "香港快运", "香港国际机场(HKG)", "13:30", "曼谷素万那普(BKK)", "15:30", "约3小时", "¥1,280", "Flight.info 显示 UO700 自 2026-03-29 至 2026-10-15 为 13:30→15:30；Airpaz 近月价格页显示起价 US$73.47/人。"],
            ["香港→曼谷", "2026-07-10", "周五", "HX775", "香港航空", "香港国际机场(HKG)", "12:40", "曼谷素万那普(BKK)", "14:50", "约3小时10分", "¥1,600", "Airpaz 近月排班页显示 HX775 为 12:40→14:50；价格未像 UO700 那样给出稳定最低价，因此预算按更保守区间留。"],
            ["香港→曼谷", "2026-07-10", "周五", "TG629", "泰国国际航空", "香港国际机场(HKG)", "15:30", "曼谷素万那普(BKK)", "17:15", "约2小时45分", "¥2,200", "Airpaz 近月页面显示 TG629 15:30→17:15，且给出近月起价 US$149.53/人；全服务航司但价格更高。"],
            ["曼谷→清迈", "2026-07-13", "周一", "TG106", "泰国国际航空", "曼谷素万那普(BKK)", "12:00", "清迈国际机场(CNX)", "13:20", "约1小时20分", "¥760", "Airpaz 近月页面显示 TG106 为 12:00→13:20，近月起价 US$52.10/人；按两人加税费缓冲取整。"],
            ["曼谷→清迈", "2026-07-13", "周一", "TG102", "泰国国际航空", "曼谷素万那普(BKK)", "07:25", "清迈国际机场(CNX)", "08:45", "约1小时20分", "¥760", "Airpaz 近月页面显示 TG102 为 07:25→08:45；适合早班转场。"],
            ["清迈→香港", "2026-07-17", "周五", "UO755", "香港快运", "清迈国际机场(CNX)", "19:25", "香港国际机场(HKG)", "23:20", "约2小时55分", "¥1,520", "Flight.info 显示 UO755 自 2026-03-29 至 2026-10-15 为 19:25→23:20；Airpaz 近月价格页显示起价 US$86.43/人。"],
            ["清迈→香港", "2026-07-17", "周五", "UO757", "香港快运", "清迈国际机场(CNX)", "10:35", "香港国际机场(HKG)", "14:20", "约2小时45分", "¥1,300", "Airpaz 近月页面显示 UO757 为 10:35→14:20，近月起价 US$61.78/人；适合白天返程。"],
            ["核验结论", "", "", "", "", "", "", "", "", "", "", "本版已统一成 2026-07-10 出发、2026-07-17 返港的 8天7晚方案。时刻来自近月公开排班页；价格来自近月公开起价页，属于真实参考价，但 7 月实际成交价仍会波动。"],
        ],
    ),
    (
        "2_每日行程",
        [
            ["日期", "天数", "城市", "上午活动", "下午活动", "晚上活动", "住宿", "备注"],
            ["7月10日", "Day 1", "香港→曼谷", "搭乘香港直飞航班前往曼谷", "入住 Silom 片区酒店，休息调整", "Lumphini Park 周边散步或 Silom 夜市简餐", "曼谷 Silom", "建议使用 Grab 或机场快线+出租车，不建议首晚折腾太远"],
            ["7月11日", "Day 2", "曼谷", "Brunch + 暹罗商圈慢逛", "MBK / Siam Center / CentralWorld 自由活动", "Asiatique 河滨夜市", "曼谷 Silom", "这天主打轻松，适合购物和城市熟悉"],
            ["7月12日", "Day 3", "曼谷", "One Bangkok / Lumphini Park / 咖啡馆任选", "午后回酒店休息或做 SPA", "唐人街或 Silom 晚餐", "曼谷 Silom", "不排硬核大景点，给体力和天气留空间"],
            ["7月13日", "Day 4", "曼谷→清迈", "搭乘中午前航班飞清迈", "入住夜市片区酒店，午睡调整", "清迈夜市轻松逛", "清迈夜市/东城门附近", "当天只做轻量活动，降低转场疲劳"],
            ["7月14日", "Day 5", "清迈", "古城街区散步、咖啡馆、拍照", "宁曼路或 Maya 商场自由活动", "回夜市吃晚餐", "清迈夜市/东城门附近", "整天不安排必须打卡点，适合随便逛"],
            ["7月15日", "Day 6", "清迈", "大象保护营半日或一日体验", "与大象近距离互动、拍照、喂食", "回市区按摩或休息", "清迈夜市/东城门附近", "建议只选 ethical sanctuary、no riding 项目，可合法合影"],
            ["7月16日", "Day 7", "清迈", "睡到自然醒，周边早餐", "自由日：可选做饭课 / 手作 / 酒店休息", "夜市或河边餐厅", "清迈夜市/东城门附近", "给你们留整块空白时间，不必赶景点"],
            ["7月17日", "Day 8", "清迈→香港", "睡到自然醒，退房前最后整理", "白天可选 UO757 返程；若想再多留半天则选晚班 UO755", "搭乘直飞航班返港", "返程", "现在统一为 8天7晚；飞行之外有 6 个完整游玩白天"],
        ],
    ),
    (
        "3_预算明细_单房",
        [
            ["类别", "项目", "单价/人", "数量", "小计/人", "两人总计", "备注"],
            ["交通", "机票：香港→曼谷", "¥640", "1", "¥640", "¥1,280", "按 UO700 预算，含基础税费和行李缓冲"],
            ["交通", "机票：曼谷→清迈", "¥380", "1", "¥380", "¥760", "按 TG106 / TG102 近月公开起价折算并上浮缓冲"],
            ["交通", "机票：清迈→香港", "¥760", "1", "¥760", "¥1,520", "按 UO755/UO757 预算，含基础税费和行李缓冲"],
            ["住宿", "曼谷酒店（Holiday Inn Express Bangkok Sathorn by IHG，双床单房）", "¥810", "3晚/间", "¥810", "¥1,620", "Trip.com 2026 近月页面可核实酒店在售；按约 ¥540/晚保守估算"],
            ["住宿", "清迈酒店（Mövenpick Suriwongse Hotel Chiang Mai，双床单房）", "¥1,920", "4晚/间", "¥1,920", "¥3,840", "Trip.com 2026 近月页面可核实酒店在售；按约 ¥960/晚保守估算，属于更好的品牌酒店"],
            ["餐饮", "三餐+饮料", "¥800", "2人", "¥800", "¥1,600", "按 8天7晚、轻松行程估算"],
            ["交通", "香港往返机场/泰国市内交通", "¥400", "2人", "¥400", "¥800", "少跑景点，市内交通预算可进一步压缩"],
            ["活动", "大象保护营 / 合影体验", "¥380", "2人", "¥380", "¥760", "按半日 ethical sanctuary 预算估算"],
            ["活动", "咖啡馆 / 轻量消费", "¥100", "2人", "¥100", "¥200", "给自由日留少量活动弹性"],
            ["其他", "保险+应急缓冲", "¥450", "2人", "¥450", "¥900", "建议保留，不建议压到 0"],
            ["", "合计", "", "", "¥5,750", "¥11,500", "双床单房升级为 IHG + Mövenpick 后，仍控制在 ¥12,000 以内，且酒店品质明显提升"],
        ],
    ),
    (
        "4_预算明细_双房",
        [
            ["类别", "项目", "单价/人", "数量", "小计/人", "两人总计", "备注"],
            ["交通", "机票：香港→曼谷", "¥640", "1", "¥640", "¥1,280", "与单房版相同"],
            ["交通", "机票：曼谷→清迈", "¥380", "1", "¥380", "¥760", "与单房版相同"],
            ["交通", "机票：清迈→香港", "¥760", "1", "¥760", "¥1,520", "与单房版相同"],
            ["住宿", "曼谷酒店（Trinity Silom Hotel）双开", "¥660", "3晚×2间", "¥1,320", "¥2,640", "双人各住一间，按约 ¥440/晚/间估算"],
            ["住宿", "清迈酒店（GO INN Night Bazaar / 同档酒店）双开", "¥1,000", "4晚×2间", "¥1,000", "¥2,000", "统一为 4 晚清迈住宿"],
            ["餐饮", "三餐+饮料", "¥800", "2人", "¥800", "¥1,600", "与单房版相同"],
            ["交通", "香港往返机场/泰国市内交通", "¥400", "2人", "¥400", "¥800", "与单房版相同"],
            ["活动", "大象保护营 / 合影体验", "¥380", "2人", "¥380", "¥760", "与单房版相同"],
            ["活动", "咖啡馆 / 轻量消费", "¥100", "2人", "¥100", "¥200", "与单房版相同"],
            ["其他", "保险+应急缓冲", "¥450", "2人", "¥450", "¥900", "与单房版相同"],
            ["", "合计", "", "", "¥5,850", "¥11,700", "双房版仍明显低于 ¥14,000；如果清迈升级 4 星双开，总价会接近 ¥12,800-13,500"],
        ],
    ),
    (
        "5_酒店推荐",
        [
            ["城市", "区域", "酒店名称", "星级/类型", "参考价格/晚", "核验情况", "优点", "适合方案"],
            ["曼谷", "Sathorn", "Holiday Inn Express Bangkok Sathorn by IHG", "国际连锁 / IHG", "预算按约 ¥520-560/晚", "Trip.com 2026 近月详情页可核实酒店在售、品牌与评分", "品牌稳定，近 BTS Chong Nonsi，出行和吃饭都方便，双床房常见", "双床单房推荐"],
            ["曼谷", "Silom", "The Quarter Silom by UHG", "4星", "预算按约 ¥430-450/晚", "Trip.com 近月详情页与评论页可核实位置、评分和 2026 近月住客反馈", "如果你更看重性价比而不是国际品牌，可作为便宜备选", "次选"],
            ["清迈", "Night Bazaar", "Mövenpick Suriwongse Hotel Chiang Mai", "国际品牌 / Mövenpick", "预算按约 ¥900-980/晚", "Trip.com 2026 近月详情页可核实酒店在售、品牌与评分", "位置成熟，夜市门口，品牌感和舒适度都比经济型更好，适合双床单房", "双床单房推荐"],
            ["清迈", "Night Bazaar", "Dusit Princess Chiang Mai", "泰国品牌 / Dusit", "预算按约 ¥650-750/晚", "Trip.com 2026 近月详情页可核实酒店在售", "同样是有牌子的酒店，如果想再省一点可换这家", "降本备选"],
            ["结论", "", "", "", "", "", "如果你们确定住“双床单房”，最平衡的搭配就是：曼谷 IHG、清迈 Mövenpick。这样品牌感、位置和舒适度都有保证，总预算仍可控制在 12000 以内。", ""],
        ],
    ),
    (
        "6_景点清单",
        [
            ["城市", "景点名称", "类型", "推荐指数", "门票参考", "游玩时长", "最佳时间", "注意事项"],
            ["曼谷", "Asiatique 河滨夜市", "夜市", "★★★★", "免费", "2-3小时", "晚上", "适合第一晚或轻松晚间安排"],
            ["曼谷", "Siam 商圈", "购物/逛街", "★★★★", "免费", "半天-1天", "中午到晚上", "天气热时比户外更舒适"],
            ["曼谷", "Lumphini Park", "公园散步", "★★★", "免费", "1小时", "清晨/傍晚", "轻松散步即可，不必专程久留"],
            ["清迈", "大象保护营", "互动体验", "★★★★★", "约 ¥300-450/人", "半天-1天", "上午", "只选 ethical sanctuary、no riding，可喂食和合影"],
            ["清迈", "清迈夜市", "夜市", "★★★★", "免费", "2-3小时", "晚上", "适合每天自由进出，不需要完整半天"],
            ["清迈", "宁曼路", "咖啡/购物", "★★★★", "免费", "半天", "下午至晚上", "适合作为松弛半天"],
            ["清迈", "Mon Jam 或近郊山景点", "自然风景", "★★★", "交通为主", "半天", "早上", "下雨天可取消，保留弹性"],
            ["清迈", "酒店泳池 / SPA / 自由散步", "休闲", "★★★★", "弹性", "半天", "任何时间", "这次行程重点是松弛，不用强行补景点"],
        ],
    ),
    (
        "7_准备清单",
        [
            ["类别", "物品", "必需度", "备注"],
            ["证件", "护照（有效期 6 个月以上）", "★★★★★", "出入境必须"],
            ["证件", "往返机票与酒店确认单", "★★★★★", "手机和纸质各备一份更稳"],
            ["证件", "保险保单/紧急联系人", "★★★★", "建议投保含航变和医疗"],
            ["电子", "手机+充电器+充电宝", "★★★★★", "泰国高温天移动导航耗电快"],
            ["电子", "转换插头", "★★★★", "多数酒店可直接用，但备一个更稳"],
            ["衣物", "夏季轻薄衣物", "★★★★★", "7月炎热且有阵雨"],
            ["衣物", "长裤/披肩", "★★★★★", "进寺庙需要"],
            ["药品", "肠胃药、防蚊液、创可贴", "★★★★", "泰国 7 月湿热，防蚊很重要"],
            ["支付", "可境外刷卡的银行卡+少量现金", "★★★★★", "建议落地再少量取现"],
        ],
    ),
    (
        "8_实用信息_核验说明",
        [
            ["类别", "内容", "详情"],
            ["安全", "泰国旅游警察", "1155"],
            ["安全", "急救电话", "1669"],
            ["安全", "报警电话", "191"],
            ["交通", "曼谷市内移动", "白天优先 BTS/MRT，夜间优先 Grab，不建议首晚随意砍价坐 tuk-tuk"],
            ["交通", "清迈市内移动", "古城和塔佩门附近步行为主，远一点用 Grab"],
            ["核验", "航班信息真实性", "本版已用 2026 年近月公开时刻页和官方航线页重新核过“航线存在+近月时刻”，比上一版更可靠；但 2026-07 的最终出票价仍会浮动。"],
            ["核验", "住宿信息真实性", "本版把酒店全部改成可追溯到 2026 年近月公开详情页的酒店；房价使用公开价位区间并加缓冲，不再写成看似精确但难复核的单一价格。"],
            ["活动", "大象体验怎么选", "优先选可喂食、散步、拍照、不骑乘的 ethical sanctuary；如果宣传包含 riding、表演或强制洗澡，建议直接放弃。"],
            ["住宿", "你们当前版本", "已改为“双床单房”逻辑，不再做双房预算；推荐用 Holiday Inn Express Bangkok Sathorn by IHG + Mövenpick Suriwongse Hotel Chiang Mai。"],
            ["来源", "航班", "HK Express 官方促销/航线页、Airpaz 近月时刻页、Flight.info、DirectFlights（见文末说明）"],
            ["来源", "酒店", "Trip.com 2026 年近月酒店详情页公开信息"],
            ["说明", "为什么现在改成更松弛", "你们明确说了不想看宗教景点，所以这版把预算从寺庙门票和赶路里挪出来，换成大象互动和大量自由活动。"],
            ["说明", "日期统一", "本版已统一为 2026-07-10 出发、2026-07-17 返回香港，共 8 天 7 晚。"],
        ],
    ),
]


def xml_escape(text: str) -> str:
    return html.escape(text, quote=False)


def col_name(idx: int) -> str:
    out = []
    while idx:
        idx, rem = divmod(idx - 1, 26)
        out.append(chr(65 + rem))
    return "".join(reversed(out))


def sheet_xml(rows: list[list[str]], widths: list[int] | None = None) -> str:
    max_cols = max(len(r) for r in rows)
    widths = widths or [16] * max_cols
    cols = []
    for i, width in enumerate(widths, start=1):
        cols.append(f'<col min="{i}" max="{i}" width="{width}" customWidth="1"/>')
    row_xml = []
    for r_idx, row in enumerate(rows, start=1):
        cells = []
        for c_idx, value in enumerate(row, start=1):
            cell_ref = f"{col_name(c_idx)}{r_idx}"
            style = "1" if r_idx == 1 else "2"
            if value is None:
                value = ""
            if value != "" and isinstance(value, str) and value.lstrip("-").replace(".", "", 1).isdigit():
                cells.append(f'<c r="{cell_ref}" s="{style}"><v>{value}</v></c>')
            else:
                cells.append(
                    f'<c r="{cell_ref}" t="inlineStr" s="{style}"><is><t>{xml_escape(str(value))}</t></is></c>'
                )
        row_xml.append(f'<row r="{r_idx}">{"".join(cells)}</row>')
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <sheetViews><sheetView workbookViewId="0"/></sheetViews>
  <cols>{''.join(cols)}</cols>
  <sheetData>{''.join(row_xml)}</sheetData>
  <pageMargins left="0.7" right="0.7" top="0.75" bottom="0.75" header="0.3" footer="0.3"/>
</worksheet>"""


def workbook_xml() -> str:
    sheets = []
    for i, (name, _) in enumerate(SHEETS, start=1):
        sheets.append(
            f'<sheet name="{xml_escape(name)}" sheetId="{i}" r:id="rId{i}"/>'
        )
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <sheets>{''.join(sheets)}</sheets>
</workbook>"""


def workbook_rels_xml() -> str:
    rels = []
    for i in range(1, len(SHEETS) + 1):
        rels.append(
            f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>'
        )
    rels.append(
        f'<Relationship Id="rId{len(SHEETS)+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    )
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  {''.join(rels)}
</Relationships>"""


def root_rels_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>"""


def content_types_xml() -> str:
    overrides = [
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>',
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>',
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>',
    ]
    for i in range(1, len(SHEETS) + 1):
        overrides.append(
            f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        )
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  {''.join(overrides)}
</Types>"""


def styles_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <fonts count="2">
    <font><sz val="11"/><name val="Aptos"/></font>
    <font><b/><color rgb="FFFFFFFF"/><sz val="11"/><name val="Aptos"/></font>
  </fonts>
  <fills count="3">
    <fill><patternFill patternType="none"/></fill>
    <fill><patternFill patternType="gray125"/></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FF1F4E78"/><bgColor indexed="64"/></patternFill></fill>
  </fills>
  <borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>
  <cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
  <cellXfs count="3">
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
    <xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf>
  </cellXfs>
  <cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>
</styleSheet>"""


def app_xml() -> str:
    titles = "".join(f"<vt:lpstr>{xml_escape(name)}</vt:lpstr>" for name, _ in SHEETS)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
 xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Codex</Application>
  <TitlesOfParts>
    <vt:vector size="{len(SHEETS)}" baseType="lpstr">{titles}</vt:vector>
  </TitlesOfParts>
  <HeadingPairs>
    <vt:vector size="2" baseType="variant">
      <vt:variant><vt:lpstr>Worksheets</vt:lpstr></vt:variant>
      <vt:variant><vt:i4>{len(SHEETS)}</vt:i4></vt:variant>
    </vt:vector>
  </HeadingPairs>
</Properties>"""


def core_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
 xmlns:dc="http://purl.org/dc/elements/1.1/"
 xmlns:dcterms="http://purl.org/dc/terms/"
 xmlns:dcmitype="http://purl.org/dc/dcmitype/"
 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:creator>Codex</dc:creator>
  <cp:lastModifiedBy>Codex</cp:lastModifiedBy>
  <dc:title>泰国旅行规划核验中文版</dc:title>
  <dc:description>2026年7月香港/曼谷/清迈双人行程，含单房与双房预算。</dc:description>
</cp:coreProperties>"""


def build() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists():
        OUT.unlink()
    with ZipFile(OUT, "w", compression=ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml())
        zf.writestr("_rels/.rels", root_rels_xml())
        zf.writestr("docProps/app.xml", app_xml())
        zf.writestr("docProps/core.xml", core_xml())
        zf.writestr("xl/workbook.xml", workbook_xml())
        zf.writestr("xl/_rels/workbook.xml.rels", workbook_rels_xml())
        zf.writestr("xl/styles.xml", styles_xml())
        widths = [14, 14, 10, 14, 14, 18, 12, 18, 12, 12, 14, 48]
        for i, (_, rows) in enumerate(SHEETS, start=1):
            zf.writestr(f"xl/worksheets/sheet{i}.xml", sheet_xml(rows, widths))


if __name__ == "__main__":
    build()
    print(OUT)
