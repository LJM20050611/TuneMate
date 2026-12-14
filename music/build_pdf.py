# -*- coding: utf-8 -*-
"""
Generate a formal, professionally typeset PDF for the TuneMate design document.
Content is preserved from the original PDF; only styling & layout are refined.
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, Preformatted, ListFlowable, ListItem, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

# ---------- Register Chinese fonts ----------
FONT_DIR = "C:/Windows/Fonts"
pdfmetrics.registerFont(TTFont("SimSun", os.path.join(FONT_DIR, "simsun.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("NSimSun", os.path.join(FONT_DIR, "simsun.ttc"), subfontIndex=1))
pdfmetrics.registerFont(TTFont("SimHei", os.path.join(FONT_DIR, "simhei.ttf")))
pdfmetrics.registerFont(TTFont("MSYaHei", os.path.join(FONT_DIR, "msyh.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("MSYaHeiBold", os.path.join(FONT_DIR, "msyhbd.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("Courier", os.path.join(FONT_DIR, "cour.ttf")))
pdfmetrics.registerFont(TTFont("CourierBold", os.path.join(FONT_DIR, "courbd.ttf")))

registerFontFamily("SimSun", normal="SimSun", bold="SimHei", italic="SimSun", boldItalic="SimHei")
registerFontFamily("MSYaHei", normal="MSYaHei", bold="MSYaHeiBold", italic="MSYaHei", boldItalic="MSYaHeiBold")

# ---------- Color palette (formal navy) ----------
NAVY = colors.HexColor("#1e3a8a")
NAVY_LIGHT = colors.HexColor("#3b82f6")
TEXT = colors.HexColor("#1f2937")
MUTED = colors.HexColor("#6b7280")
BORDER = colors.HexColor("#cbd5e1")
ROW_ALT = colors.HexColor("#f8fafc")
CODE_BG = colors.HexColor("#f1f5f9")
DECL_BG = colors.HexColor("#fffbeb")
DECL_BORDER = colors.HexColor("#fde68a")
HILITE_BG = colors.HexColor("#eff6ff")
HILITE_BORDER = colors.HexColor("#bfdbfe")
FLOW_BG = colors.HexColor("#f8fafc")
FLOW_BORDER = colors.HexColor("#94a3b8")

# ---------- Styles ----------
styles = getSampleStyleSheet()

style_body = ParagraphStyle(
    "Body", parent=styles["BodyText"],
    fontName="SimSun", fontSize=10.5, leading=18,
    textColor=TEXT, alignment=TA_JUSTIFY,
    firstLineIndent=21, spaceAfter=6,
)
style_body_noindent = ParagraphStyle(
    "BodyNoIndent", parent=style_body, firstLineIndent=0,
)
style_h2 = ParagraphStyle(
    "H2", parent=styles["Heading1"],
    fontName="SimHei", fontSize=17, leading=24,
    textColor=NAVY, spaceBefore=18, spaceAfter=8,
)
style_h3 = ParagraphStyle(
    "H3", parent=styles["Heading2"],
    fontName="SimHei", fontSize=13, leading=20,
    textColor=TEXT, spaceBefore=12, spaceAfter=4,
)
style_h4 = ParagraphStyle(
    "H4", parent=styles["Heading3"],
    fontName="MSYaHeiBold", fontSize=11.5, leading=18,
    textColor=colors.HexColor("#374151"), spaceBefore=10, spaceAfter=4,
)
style_code = ParagraphStyle(
    "Code", parent=styles["Code"],
    fontName="NSimSun", fontSize=9, leading=15,
    textColor=colors.HexColor("#1e293b"),
    leftIndent=0, backColor=CODE_BG, borderColor=BORDER,
    borderWidth=0.5, borderPadding=10, spaceBefore=6, spaceAfter=10,
)
style_table_header = ParagraphStyle(
    "TH", fontName="MSYaHeiBold", fontSize=10, leading=15,
    textColor=colors.white, alignment=TA_LEFT,
)
style_table_cell = ParagraphStyle(
    "TD", fontName="SimSun", fontSize=9.5, leading=16,
    textColor=TEXT, alignment=TA_LEFT,
)
style_bullet = ParagraphStyle(
    "Bullet", parent=style_body, firstLineIndent=0, leftIndent=18,
    bulletIndent=4, spaceAfter=4,
)

# ---------- Header / Footer ----------
def header_footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    # Header line
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.4)
    canvas.line(2.4 * cm, h - 1.8 * cm, w - 2.4 * cm, h - 1.8 * cm)
    canvas.setFont("MSYaHei", 8.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(2.4 * cm, h - 1.55 * cm, "TuneMate｜AI 歌单整理管家 — 项目设计文档")
    canvas.setFont("MSYaHei", 8.5)
    canvas.setFillColor(colors.HexColor("#9ca3af"))
    canvas.drawRightString(w - 2.4 * cm, h - 1.55 * cm, "Confidential · Demo")
    # Footer
    canvas.setStrokeColor(BORDER)
    canvas.line(2.4 * cm, 1.8 * cm, w - 2.4 * cm, 1.8 * cm)
    canvas.setFont("MSYaHei", 8.5)
    canvas.setFillColor(MUTED)
    canvas.drawCentredString(w / 2.0, 1.45 * cm, f"第 {doc.page} 页")
    canvas.restoreState()

def cover_page(canvas, doc):
    # Empty header/footer on cover
    pass

# ---------- Helpers ----------
def p(text, style=style_body):
    return Paragraph(text, style)

def bullet_list(items, style=style_bullet, bullet_color=NAVY_LIGHT):
    """Build a bulleted list using a one-column table for clean bullets."""
    flows = []
    for item in items:
        # Use a table row: bullet cell + text cell
        t = Table(
            [[Paragraph(f'<font color="{bullet_color.hexval()}">■</font>',
                        ParagraphStyle("b", fontName="SimSun", fontSize=7, leading=10)),
              Paragraph(item, style)]],
            colWidths=[12, None],
        )
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (0, 0), 0),
            ("RIGHTPADDING", (0, 0), (0, 0), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
            ("LEFTPADDING", (1, 0), (1, 0), 0),
        ]))
        flows.append(t)
    return flows

def numbered_item(num, title, body):
    return Paragraph(
        f'<font name="SimHei" color="{NAVY.hexval()}">{num}</font>&nbsp;&nbsp;'
        f'<font name="SimHei">{title}</font><br/>{body}',
        style_body_noindent
    )

def make_table(headers, rows, col_widths=None):
    data = [[Paragraph(h, style_table_header) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), style_table_cell) for c in row])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, ROW_ALT]),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
    ]))
    return t

def code_block(text):
    return Preformatted(text, style_code)

def box(text, bg, border, padding=12):
    t = Table([[Paragraph(text, style_body_noindent)]], colWidths=[None])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.8, border),
        ("TOPPADDING", (0, 0), (-1, -1), padding),
        ("BOTTOMPADDING", (0, 0), (-1, -1), padding),
        ("LEFTPADDING", (0, 0), (-1, -1), padding + 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), padding + 4),
    ]))
    return t

# ---------- Build document ----------
output_path = r"d:\study\端的个人空间\音乐AI推荐\music\TuneMate_AI歌单整理管家_项目设计文档.pdf"

doc = BaseDocTemplate(
    output_path, pagesize=A4,
    leftMargin=2.4 * cm, rightMargin=2.4 * cm,
    topMargin=2.6 * cm, bottomMargin=2.4 * cm,
    title="TuneMate｜AI 歌单整理管家 — 项目设计文档",
    author="TuneMate",
)

frame_normal = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
frame_cover = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="cover")

doc.addPageTemplates([
    PageTemplate(id="cover", frames=[frame_cover], onPage=cover_page),
    PageTemplate(id="normal", frames=[frame_normal], onPage=header_footer),
])

story = []

# ===================== COVER =====================
story.append(Spacer(1, 4 * cm))
story.append(Paragraph("PROJECT DESIGN DOCUMENT", ParagraphStyle(
    "coverbrand", fontName="MSYaHei", fontSize=11, textColor=MUTED,
    alignment=TA_CENTER, letterSpacing=8, leading=16)))
story.append(Spacer(1, 1.0 * cm))
story.append(Paragraph("TuneMate｜AI 歌单整理管家", ParagraphStyle(
    "covertitle", fontName="SimHei", fontSize=30, textColor=colors.HexColor("#111827"),
    alignment=TA_CENTER, leading=40, letterSpacing=2)))
story.append(Spacer(1, 0.4 * cm))
story.append(Paragraph("项 目 设 计 文 档", ParagraphStyle(
    "coversub", fontName="SimHei", fontSize=15, textColor=colors.HexColor("#374151"),
    alignment=TA_CENTER, leading=22, letterSpacing=6)))
story.append(Spacer(1, 1.8 * cm))

meta = Table([[Paragraph(
    '<font name="SimHei">项目定位：</font>独立 AI 应用 Demo<br/>'
    '<font name="SimHei">技术栈：</font>Vue3 + TypeScript + Vite ｜ Java 21 + Spring Boot ｜ MySQL ｜ 大模型 API<br/>'
    '<font name="SimHei">文档版本：</font>V1 · 第一版 Demo',
    style_body_noindent)]], colWidths=[None])
meta.setStyle(TableStyle([
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("TOPPADDING", (0, 0), (-1, -1), 14),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 14),
    ("LINEABOVE", (0, 0), (-1, 0), 1, BORDER),
    ("LINEBELOW", (0, 0), (-1, 0), 1, BORDER),
]))
story.append(meta)
story.append(Spacer(1, 1.8 * cm))
story.append(Paragraph(
    "本项目为个人作品 Demo，并非 QQ 音乐官方产品。<br/>"
    "不接入 QQ 音乐账号，不同步、不修改平台真实歌单。",
    ParagraphStyle("covernote", fontName="MSYaHei", fontSize=9.5,
                   textColor=colors.HexColor("#9ca3af"), alignment=TA_CENTER, leading=20)))

story.append(PageBreak())

# Switch to normal template with header/footer
from reportlab.platypus import NextPageTemplate
story.insert(-1, NextPageTemplate("normal"))
# Actually NextPageTemplate must be before PageBreak. Let's fix ordering:
# We'll rebuild: put NextPageTemplate('normal') then PageBreak.

# ===================== 1. 项目概述 =====================
story.append(Paragraph("1. 项目概述", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

story.append(p('<font name="SimHei">项目名称：</font>TuneMate｜AI 歌单整理管家'))
story.append(p('<font name="SimHei">项目定位：</font>面向 QQ 音乐等音乐平台用户的独立 AI 应用 Demo，通过 AI 辅助用户完成个人歌单的整理与分类。'))

decl_items = [
    "本项目为个人作品 Demo，并非 QQ 音乐官方产品。",
    "不接入 QQ 音乐账号，不同步平台真实歌单，不修改平台数据。",
    "用户通过导出 / 复制的方式提供歌曲清单（CSV 文件），TuneMate 基于清单完成分析与整理建议。",
]
decl_content = Paragraph(
    '<font name="SimHei" color="#92400e">重要声明</font><br/>' +
    "<br/>".join([f'■ {i}' for i in decl_items]),
    ParagraphStyle("decl", fontName="SimSun", fontSize=10.5, leading=19,
                   textColor=colors.HexColor("#78350f"), backColor=DECL_BG,
                   borderColor=DECL_BORDER, borderWidth=0.8, borderPadding=12,
                   spaceBefore=6, spaceAfter=10)
)
story.append(decl_content)

story.append(p('<font name="SimHei">技术栈：</font>Vue3 + TypeScript + Vite ｜ Java 21 + Spring Boot ｜ MySQL ｜ 大模型 API'))

# ===================== 2. 项目背景 =====================
story.append(Paragraph("2. 项目背景与用户痛点", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

story.append(p("本项目源于个人作为 QQ 音乐长期用户的真实使用体验，是一次个人体验驱动的产品探索，而非基于正式用户调研的产品立项。"))

story.append(Paragraph("2.1 真实使用中的问题", style_h3))

story.append(p('<font name="SimHei">（1）歌曲越攒越多，失去掌控感</font><br/>'
               '长期使用后，"我喜欢"和自建歌单中的歌曲数量增长到几百甚至上千首。收藏时毫不犹豫，回头想找某首歌时却只能依靠模糊的记忆搜索。'))
story.append(p('<font name="SimHei">（2）歌曲分散，分类维度混乱</font><br/>'
               '有的歌单按歌手建，有的按心情建，有的按年代建，还有的纯粹是临时起意。同一首歌可能同时存在于多个歌单，也可能哪个都不属于，分类标准不统一导致歌单整体结构越来越乱。'))
story.append(p('<font name="SimHei">（3）想按情绪 / 场景听歌时，找不到对应的歌单</font><br/>'
               '例如"深夜想听点安静的歌"或"通勤路上想要节奏感强的歌"，需要打开多个歌单逐个翻找、试听，体验成本高。'))
story.append(p('<font name="SimHei">（4）整理歌单需要持续投入，动力不足</font><br/>'
               '人工整理意味着逐首试听、判断、拖动归类。面对几百首歌，这个工作量足以让大多数用户放弃——问题不在于用户不知道歌单该整理，而在于整理的成本太高。'))

story.append(Paragraph("2.2 产品机会", style_h3))
story.append(p("整理歌单的痛点恰好与 AI 的能力匹配：分类、归纳、生成建议恰好是大模型擅长的事情。TuneMate 的核心思路是——AI 负责批量分析和生成建议，用户负责低成本地确认，把\"逐首人工整理\"变成\"批量确认\"，将整理成本降低一个数量级。"))

# ===================== 3. 产品方案 =====================
story.append(Paragraph("3. 产品方案与核心功能", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

story.append(Paragraph("3.1 核心流程", style_h3))
flow1 = Table([[Paragraph(
    "上传歌曲清单 &nbsp;→&nbsp; 基础数据分析 &nbsp;→&nbsp; AI 智能分类 &nbsp;→&nbsp; 生成整理建议 &nbsp;→&nbsp; 用户确认",
    ParagraphStyle("flow", fontName="MSYaHei", fontSize=10.5, textColor=colors.HexColor("#334155"),
                   alignment=TA_CENTER, leading=18))]], colWidths=[None])
flow1.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), FLOW_BG),
    ("BOX", (0, 0), (-1, -1), 0.8, FLOW_BORDER),
    ("TOPPADDING", (0, 0), (-1, -1), 12),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
]))
story.append(flow1)
story.append(Spacer(1, 4))

story.append(Paragraph("3.2 第一版功能范围", style_h3))

story.append(Paragraph("功能一：歌单导入", style_h4))
story.extend(bullet_list([
    "支持 CSV 文件上传（包含歌曲名称、歌手、专辑三个字段）。",
    "解析并校验 CSV 格式，提示字段缺失或格式错误的行。",
    "展示导入成功的歌曲数量。",
]))

story.append(Paragraph("功能二：歌单分析（规则逻辑，非 AI）", style_h4))
story.extend(bullet_list([
    "统计歌曲总数、歌手数量、专辑数量。",
    "识别重复记录（歌曲名 + 歌手名完全一致的视为重复）。",
    "生成基础歌单画像：Top 歌手、Top 专辑、歌曲名关键词分布。",
]))

story.append(Paragraph("功能三：AI 智能分类", style_h4))
story.extend(bullet_list([
    "基于歌曲名称、歌手、专辑文本信息，由大模型辅助分类。",
    "内置示例分类维度：深夜独处、日常通勤、情绪治愈、经典华语、活力节奏。",
    "每首歌曲展示分类理由，便于用户判断。",
    "无法可靠判断的歌曲标记为待确认，不强行归类。",
]))

story.append(Paragraph("功能四：AI 整理建议", style_h4))
story.extend(bullet_list([
    "基于分析结果生成三类建议：",
]))
story.extend(bullet_list([
    "去重建议：列出疑似重复的歌曲对，用户确认后给出移除方案；",
    "歌单拆分建议：将混合大歌单按分类维度拆分为多个主题歌单；",
    "歌手归集建议：同一歌手的歌曲数量超过阈值时，建议建立歌手专属歌单。",
], bullet_color=colors.HexColor("#94a3b8")))
story.extend(bullet_list([
    "生成简洁的整理报告（Markdown 文本）。",
    "每条建议可单独确认或忽略，确认结果记录到数据库。",
]))

story.append(Paragraph("3.3 明确不在第一版范围内", style_h3))
story.extend(bullet_list([
    "QQ 音乐账号授权与真实歌单同步",
    "自动修改平台歌单",
    "音频识别 / 听歌识曲",
    "个性化推荐算法（协同过滤、向量召回等）",
]))

# ===================== 4. 核心业务流程 =====================
story.append(Paragraph("4. 核心业务流程", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

story.append(p("用户上传 CSV，后端解析校验入库；规则引擎执行统计分析并返回歌单画像；用户触发 AI 分类，后端组装结构化 Prompt 调用大模型，校验返回 JSON 后入库；前端展示分类结果与整理建议；用户逐条确认或忽略建议；后端生成最终整理报告。"))

story.append(p('<font name="SimHei">流程图示：</font>'))
flow2 = Table([[Paragraph(
    "用户 → 上传 CSV → 后端解析入库 → 规则统计分析 → 展示歌单画像 → 用户触发 AI 分类 → 大模型分类 → 后端校验入库 → 展示分类结果与建议 → 用户确认 / 忽略 → 生成整理报告",
    ParagraphStyle("flow2", fontName="MSYaHei", fontSize=10, textColor=colors.HexColor("#334155"),
                   alignment=TA_CENTER, leading=18))]], colWidths=[None])
flow2.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), FLOW_BG),
    ("BOX", (0, 0), (-1, -1), 0.8, FLOW_BORDER),
    ("TOPPADDING", (0, 0), (-1, -1), 12),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
]))
story.append(flow2)
story.append(Spacer(1, 6))

story.append(box(
    '<font name="SimHei" color="#1e3a8a">关键设计：</font>'
    'AI 分类和生成建议是异步友好的接口（轮询任务状态），避免大模型响应慢导致 HTTP 超时，也为后续接入流式输出预留空间（第一版不实现流式）。',
    HILITE_BG, HILITE_BORDER))

# ===================== 5. AI 实现方案 =====================
story.append(Paragraph("5. AI 实现方案", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

story.append(Paragraph("5.1 设计原则", style_h3))
story.append(make_table(
    ["原则", "说明"],
    [
        ["AI 不编造", "模型只允许对输入清单中的歌曲进行分类，返回的歌曲必须能在原始数据中匹配到"],
        ["不确定即标记", '置信不足的分类输出 uncertain，前端展示为"待确认"，不混入正常分类'],
        ["规则与 AI 分工", "统计、去重等确定性任务由规则代码完成，语义判断交给大模型"],
        ["诚实的能力边界", "仅凭歌曲名 / 歌手 / 专辑文本，无法准确识别歌曲真实音乐风格，分类结果是基于文本线索的推测，页面需向用户明示这一点"],
    ],
    col_widths=[3.2 * cm, None]
))

story.append(Paragraph("5.2 六步 AI 处理流程", style_h3))
steps = [
    ("第一步：", "后端基础数据处理。规则引擎完成 CSV 解析、去重标记、统计计算，产出干净的歌曲列表。"),
    ("第二步：", "组织结构化输入。将歌曲列表序列化为 JSON 数组，附带分类维度定义，作为 Prompt 的一部分。"),
    ("第三步：", "调用大模型辅助分类。发送系统 Prompt + 结构化输入，要求模型逐首分析。"),
    ("第四步：", "要求模型返回结构化 JSON。通过 Prompt 强约束输出格式，便于程序解析。"),
    ("第五步：", "后端校验模型返回结果。逐条校验返回的歌曲 ID 是否存在于原始导入数据；分类值是否在预定义维度内；JSON 解析失败时自动重试一次，仍失败则整体标记任务失败并提示用户。校验通过的分类才写入 <font name='Courier'>song_category</font> 表。"),
    ("第六步：", "结果展示。前端展示每首歌的分类结果与理由，待确认的歌曲单独成组展示。"),
]
for title, body in steps:
    story.append(p(f'<font name="SimHei" color="{NAVY.hexval()}">{title}</font>{body}'))

story.append(Paragraph("5.3 Prompt 示例", style_h3))
prompt_text = """【系统角色】
你是一个歌单整理助手。用户会提供一份歌曲清单和一组预定义分类维度。
你的任务是为每首歌曲选择一个最合适的分类，并给出简短理由。

【硬性规则】
1. 你只能对输入清单中出现的歌曲进行分类，绝对不允许添加、
   虚构或猜测清单之外的歌曲。
2. 每首歌的分类必须是给定分类维度之一；如果没有足够把握，
   分类必须填写 "uncertain"。
3. 理由不超过 30 字，基于歌曲名、歌手、专辑等文本线索说明。
4. 仅输出 JSON，不要输出任何其他文字。

【输出格式】
{
  "results": [
    {
      "id": 101,
      "category": "经典华语",
      "reason": "周杰伦经典代表作，华语流行"
    }
  ]
}

【分类维度】
深夜独处 / 日常通勤 / 情绪治愈 / 经典华语 / 活力节奏

【歌曲清单】
（此处插入第二步生成的结构化 JSON）"""
story.append(code_block(prompt_text))

story.append(Paragraph("5.4 模型返回与校验示例", style_h3))
story.append(p('<font name="SimHei">模型返回：</font>'))
story.append(code_block('''{
  "results": [
    {"id": 101, "category": "经典华语", "reason": "周杰伦经典代表作，华语流行"},
    {"id": 102, "category": "uncertain", "reason": "日语歌曲，文本线索不足"}
  ]
}'''))

story.append(p('<font name="SimHei">后端校验逻辑（Java 伪代码）：</font>'))
story.append(code_block('''for (ClassificationResult r : llmResponse.getResults()) {
    Song song = songMap.get(r.getId());           // ① id 必须存在
    if (song == null) continue;                    //    不存在 → 丢弃
    if (!VALID_CATEGORIES.contains(r.getCategory())
            || "uncertain".equals(r.getCategory())) {
        r.setCategory("uncertain");                // ② 非法/不确定 → 待确认
    }
    saveValidatedResult(r);                        // ③ 校验通过才入库
}'''))

story.append(Paragraph("5.5 规则处理 vs 大模型处理", style_h3))
story.append(make_table(
    ["任务", "处理方式", "原因"],
    [
        ["CSV 解析、格式校验", "规则代码", "确定性任务，代码更可靠"],
        ["数量统计、Top 歌手 / 专辑", "规则代码（SQL / Stream）", "不需要语义理解"],
        ["重复记录识别", "规则代码", "歌曲名 + 歌手精确匹配，规则即可"],
        ["歌曲语义分类", "大模型", "需要理解文本背后的情绪、场景语义"],
        ["整理建议生成", "大模型生成初稿 + 规则校验", "建议基于分析数据，由模型组织语言"],
    ],
    col_widths=[4.0 * cm, 4.2 * cm, None]
))

# ===================== 6. 系统技术架构 =====================
story.append(Paragraph("6. 系统技术架构", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

story.append(Paragraph("6.1 整体架构", style_h3))
story.append(p("系统采用单体架构：前端 Vue3 + TypeScript + Vite，通过 REST API 与后端交互；后端 Java 21 + Spring Boot，内部分为接口层（Controller）、业务层（Service，含规则分析模块、LLM 调用模块、校验模块）、数据访问层（Mapper / MyBatis）；数据存储使用 MySQL；AI 能力通过大模型 API 接入。无中间件，便于本地运行和 Demo 演示。"))

story.append(p('<font name="SimHei">架构分层：</font>'))
story.extend(bullet_list([
    '<font name="SimHei">前端：</font>Vue3 + TypeScript + Vite —— 上传、分析展示、分类结果、建议确认',
    '<font name="SimHei">接口层：</font>Controller —— REST API',
    '<font name="SimHei">业务层：</font>规则分析模块（统计 / 去重 / 画像）、LLM 调用模块（Prompt 组装 / 重试）、校验模块（ID / 分类校验）',
    '<font name="SimHei">数据层：</font>MyBatis Mapper → MySQL',
    '<font name="SimHei">外部依赖：</font>大模型 API',
]))

story.append(Paragraph("6.2 前后端职责划分", style_h3))
story.append(p('<font name="SimHei">前端职责：</font>CSV 文件选择与上传、前端基础格式预校验；三个区域的展示与状态流转（上传中 / 分析中 / 待确认等）；分类结果的浏览、待确认歌曲的人工调整；建议的逐条确认 / 忽略交互、最终报告展示。'))
story.append(p('<font name="SimHei">后端职责：</font>CSV 解析、清洗、入库；统计分析（规则引擎）；Prompt 组装、大模型调用、结果校验与持久化；建议生成与用户确认结果的存储；大模型调用失败的降级与重试。'))

story.append(Paragraph("6.3 AI 调用流程", style_h3))
story.append(p("前端请求分类 → Controller 创建 <font name='Courier'>ai_task</font>（status=PENDING）→ Service 组装 Prompt（含歌曲清单 + 分类维度）→ 调用大模型 API（超时 60s，失败重试 1 次）→ 解析返回 JSON（失败则重试 1 次或标记 FAILED）→ 校验模块逐条校验（ID 存在性、分类合法性）→ 写入 <font name='Courier'>song_category</font> 表，<font name='Courier'>ai_task</font> 置为 SUCCESS → 生成整理建议，写入 <font name='Courier'>suggestion</font> 表。前端轮询任务状态，完成后拉取结果。"))

# ===================== 7. 数据库与接口设计 =====================
story.append(Paragraph("7. 数据库与接口设计", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

story.append(Paragraph("7.1 核心表设计（MySQL）", style_h3))
sql_text = """-- 导入批次
CREATE TABLE import_batch (
  id           BIGINT PRIMARY KEY AUTO_INCREMENT,
  file_name    VARCHAR(255) NOT NULL,
  total_count  INT NOT NULL,          -- 清单总条数
  valid_count  INT NOT NULL,          -- 成功导入条数
  created_at   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 歌曲（归属某次导入）
CREATE TABLE song (
  id           BIGINT PRIMARY KEY AUTO_INCREMENT,
  batch_id     BIGINT NOT NULL,
  title        VARCHAR(255) NOT NULL,
  artist       VARCHAR(255) NOT NULL,
  album        VARCHAR(255),
  duplicate    TINYINT DEFAULT 0,     -- 是否疑似重复
  created_at   DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (batch_id) REFERENCES import_batch(id)
);

-- AI 分类任务
CREATE TABLE ai_task (
  id           BIGINT PRIMARY KEY AUTO_INCREMENT,
  batch_id     BIGINT NOT NULL,
  task_type    VARCHAR(32) NOT NULL,  -- CLASSIFY / SUGGEST
  status       VARCHAR(16) NOT NULL,  -- PENDING/SUCCESS/FAILED
  created_at   DATETIME DEFAULT CURRENT_TIMESTAMP,
  finished_at  DATETIME
);

-- 歌曲分类结果
CREATE TABLE song_category (
  id           BIGINT PRIMARY KEY AUTO_INCREMENT,
  song_id      BIGINT NOT NULL,
  category     VARCHAR(64) NOT NULL,  -- 预定义维度或 'uncertain'
  reason       VARCHAR(128),          -- 分类理由
  confirmed    TINYINT DEFAULT 0,     -- 用户是否已确认
  FOREIGN KEY (song_id) REFERENCES song(id)
);

-- 整理建议
CREATE TABLE suggestion (
  id           BIGINT PRIMARY KEY AUTO_INCREMENT,
  batch_id     BIGINT NOT NULL,
  type         VARCHAR(32) NOT NULL,  -- DEDUP / SPLIT / ARTIST
  content      TEXT NOT NULL,         -- 建议内容 JSON
  status       VARCHAR(16) NOT NULL DEFAULT 'PENDING', -- PENDING/ACCEPTED/IGNORED
  created_at   DATETIME DEFAULT CURRENT_TIMESTAMP
);"""
story.append(code_block(sql_text))

story.append(Paragraph("7.2 核心 API 设计", style_h3))
story.append(make_table(
    ["方法", "路径", "说明"],
    [
        ["POST", "/api/imports", "上传 CSV，返回批次 ID 与导入统计"],
        ["GET", "/api/imports/{id}/stats", "基础分析结果（歌曲数、歌手数、画像）"],
        ["POST", "/api/imports/{id}/classify", "触发 AI 分类任务，返回任务 ID"],
        ["GET", "/api/ai-tasks/{id}", "查询任务状态（前端轮询）"],
        ["GET", "/api/imports/{id}/categories", "获取分类结果（含理由与待确认列表）"],
        ["GET", "/api/imports/{id}/suggestions", "获取整理建议列表"],
        ["PUT", "/api/suggestions/{id}", "确认或忽略某条建议"],
        ["PUT", "/api/categories/{id}", "用户修改某首歌的分类（待确认歌曲的人工调整）"],
    ],
    col_widths=[1.8 * cm, 6.0 * cm, None]
))

# ===================== 8. Demo 页面设计 =====================
story.append(Paragraph("8. Demo 页面设计", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

story.append(p("单页应用，深色背景 + 音乐产品的现代感设计，页面纵向分为三个区域，随流程推进依次激活。"))

story.append(Paragraph("8.1 区域一：歌单上传区", style_h3))
story.extend(bullet_list([
    '<font name="SimHei">初始状态：</font>虚线框拖拽 / 点击上传区域，提示"上传 CSV 歌曲清单（需包含：歌曲名称、歌手、专辑）"。',
    '<font name="SimHei">上传中：</font>进度提示，解析完成后展示导入结果卡片——"成功导入 237 首 / 3 行格式异常已跳过"。',
    '<font name="SimHei">异常处理：</font>格式错误时展示具体错误信息（如"第 12 行缺少歌手字段"），允许重新上传。',
    "导入成功后区域折叠为摘要条，页面自动滚动到分析区。",
]))

story.append(Paragraph("8.2 区域二：歌单分析区", style_h3))
story.extend(bullet_list([
    '<font name="SimHei">加载状态：</font>骨架屏动画 + "正在分析歌单…"。',
    '<font name="SimHei">展示内容（规则分析结果）：</font>三个统计卡片（歌曲总数 / 歌手数量 / 疑似重复数）；歌单画像：Top 5 歌手、Top 5 专辑（横向条形图）；重复歌曲列表（可展开查看）。',
    '<font name="SimHei">操作：</font>主按钮"开始 AI 智能分类"，点击进入区域三流程。',
]))

story.append(Paragraph("8.3 区域三：AI 分类与整理建议区", style_h3))

story.append(Paragraph("AI 分类部分", style_h4))
story.extend(bullet_list([
    '<font name="SimHei">分类中：</font>状态提示"AI 正在理解你的歌单，约需 10–30 秒"（轮询任务状态）。',
    '<font name="SimHei">分类完成：</font>按分类维度分组的歌曲卡片列表，每首歌 hover / 展开显示分类理由。',
    '<font name="SimHei">待确认分组：</font>单独区块展示，标注"AI 对该歌曲的分类把握不足"，用户可手动选择分类（下拉选择预定义维度），修改后状态变为"已确认"。',
    '页面顶部注明提示文案："分类基于歌曲文本信息生成，仅供参考"。',
]))

story.append(Paragraph("整理建议部分", style_h4))
story.extend(bullet_list([
    "建议以卡片列表展示，每条卡片包含：建议类型标签（去重 / 拆分 / 归集）、建议描述、影响的歌曲数量。",
    "每张卡片两个操作按钮：采纳 / 忽略，操作后卡片状态变化（采纳变为绿色已采纳；忽略置灰已忽略），结果实时保存。",
    "全部处理完毕后，展示最终整理报告（Markdown 渲染），包含采纳的建议摘要和分类统计，支持复制为文本。",
]))

# ===================== 9. 项目技术亮点 =====================
story.append(Paragraph("9. 项目技术亮点", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

highlights = [
    ("1. AI 与传统业务逻辑的合理分工：", "统计、去重等确定性任务用规则代码，语义分类交给大模型。这不是简单的\"调个 API\"，而是对\"哪些事该让 AI 做\"的产品判断——避免用大模型做它做不好的确定性计算，也避免用规则代码硬做语义理解。"),
    ("2. 大模型结构化输出：", "通过 Prompt 强约束 JSON 输出格式，配合后端自动解析，使模型结果可以直接进入业务数据流，是 AI 应用工程化的基础能力。"),
    ("3. AI 结果校验机制（防幻觉）：", "三道校验——返回的歌曲 ID 必须在原始数据中可匹配（防编造）、分类值必须在预定义维度内（防越界）、解析失败自动重试与降级（防脆断）。这体现了对\"模型不可全信\"这一 AI 工程基本原则的实践。"),
    ("4. 歌单数据处理：", "CSV 解析容错、重复检测、画像统计，覆盖了从原始文件到结构化数据的完整 ETL 链路，数据规模虽小，但流程完整。"),
    ("5. 前后端完整业务闭环：", "上传 → 分析 → AI 分类 → 建议确认 → 报告输出，覆盖全栈工程师岗位所要求的端到端能力：前端状态管理、后端分层架构、数据库设计、异步任务处理、第三方 API 集成。"),
]
for title, body in highlights:
    story.append(p(f'<font name="SimHei" color="{NAVY.hexval()}">{title}</font>{body}'))

story.append(box(
    '<font name="SimHei" color="#1e3a8a">实现难度说明（不夸大）：</font>'
    '本项目不涉及高并发、分布式或复杂算法，难点集中在 AI 结果的可靠性处理、Prompt 工程和前后端状态流转的正确性上——这正是一个 AI 应用 Demo 应有的复杂度。',
    HILITE_BG, HILITE_BORDER))

# ===================== 10. 第一版实现范围 =====================
story.append(Paragraph("10. 第一版实现范围", style_h2))
story.append(HRFlowable(width="100%", thickness=1.2, color=NAVY, spaceBefore=-6, spaceAfter=10))

story.append(Paragraph("已实现（第一版交付内容）", style_h3))
story.extend(bullet_list([
    "CSV 歌单导入与解析",
    "基础统计分析（数量、去重、画像）",
    "AI 智能分类（含理由展示、待确认机制）",
    "AI 整理建议（去重 / 拆分 / 归集建议 + 确认 / 忽略交互）",
    "整理报告生成与展示",
]))

story.append(Paragraph("明确不做", style_h3))
story.extend(bullet_list([
    "平台账号授权与真实歌单同步",
    "音频内容识别",
    "个性化推荐算法",
    "多用户体系（第一版为单用户本地演示，是否需要登录鉴权：待确认）",
]))

story.append(Paragraph("待确认事项", style_h3))
story.extend(bullet_list([
    "具体接入的大模型 API 供应商与模型选型：待确认",
    "CSV 字段的中文表头兼容方案（是否支持多种表头写法）：待确认",
    "AI 分类任务是否需要用户排队 / 并发限制：待确认（Demo 阶段单用户暂不涉及）",
    "待确认歌曲是否允许用户新增自定义分类维度：待确认",
]))

story.append(Spacer(1, 0.5 * cm))
story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceBefore=0, spaceAfter=8))
story.append(Paragraph(
    "本文档所有功能均严格限定在第一版 Demo 的实际开发范围内；标注\"待确认\"的技术细节将在开发过程中确定，不在本文档中预设结论。",
    ParagraphStyle("footer-note", fontName="MSYaHei", fontSize=9, textColor=MUTED, leading=16)))

# ---------- Fix cover page template switch ----------
# We need NextPageTemplate('normal') right before the PageBreak after cover.
# Rebuild the story start to insert it correctly.
cover_items = story[:story.index([s for s in story if isinstance(s, PageBreak)][0])]
page_break_idx = next(i for i, s in enumerate(story) if isinstance(s, PageBreak))
new_story = story[:page_break_idx]
new_story.append(NextPageTemplate("normal"))
new_story.append(story[page_break_idx])  # the PageBreak
new_story.extend(story[page_break_idx + 1:])

doc.build(new_story)
print(f"PDF generated: {output_path}")
