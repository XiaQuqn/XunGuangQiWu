# -*- coding: utf-8 -*-
import sys
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

DEST = sys.argv[1]

doc = Document()
style = doc.styles["Normal"]
style.font.name = "微软雅黑"
style.font.size = Pt(10)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
style.paragraph_format.space_after = Pt(4)
style.paragraph_format.line_spacing = 1.25

for s in doc.sections:
    s.top_margin = Cm(2)
    s.bottom_margin = Cm(2)
    s.left_margin = Cm(2.5)
    s.right_margin = Cm(2.5)

def scf(cell, text, bold=False, sz=Pt(9), color=None, align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    r.font.name = "微软雅黑"
    r.font.size = sz
    r.font.bold = bold
    r.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    if color: r.font.color.rgb = color
    if align is not None: p.alignment = align

def shd(row, color="D9E2F3"):
    for c in row.cells:
        shading = c._element.get_or_add_tcPr()
        el = shading.makeelement(qn("w:shd"), {qn("w:fill"): color, qn("w:val"): "clear"})
        shading.append(el)

def title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run(text)
    r.font.name = "微软雅黑"; r.font.size = Pt(18); r.font.bold = True
    r.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

def h1(text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(16); p.paragraph_format.space_after = Pt(8)
    r = p.add_run(text); r.font.name = "微软雅黑"; r.font.size = Pt(14); r.font.bold = True
    r.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

def h2(text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text); r.font.name = "微软雅黑"; r.font.size = Pt(12); r.font.bold = True
    r.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

def para(text, bold=False, italic=False, sz=Pt(10)):
    p = doc.add_paragraph(); r = p.add_run(text)
    r.font.name = "微软雅黑"; r.font.size = sz; r.font.bold = bold; r.font.italic = italic
    r.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    return p

def bul(text):
    p = doc.add_paragraph(style="List Bullet"); p.clear()
    r = p.add_run(text); r.font.name = "微软雅黑"; r.font.size = Pt(10)
    r.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

def tbl(hdrs, rows, cw=None):
    t = doc.add_table(rows=1+len(rows), cols=len(hdrs))
    t.alignment = 1; t.style = "Table Grid"
    for i, h in enumerate(hdrs):
        scf(t.rows[0].cells[i], h, bold=True, sz=Pt(9), color=RGBColor(0xFF,0xFF,0xFF))
    shd(t.rows[0], "4472C4")
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            scf(t.rows[ri+1].cells[ci], str(val), sz=Pt(8.5))
    if cw:
        for i, w in enumerate(cw):
            for rw in t.rows: rw.cells[i].width = Inches(w)
    return t

# ===== CONTENT =====
title("《循光栖物（最终版）》旧稿诊断报告")
para("源文件：循光栖物（最终版）.pptx（26 页，本次仅读取分析，未做任何修改）", italic=True, sz=Pt(9))
para("分析日期：2026-07-30　　重点检查项：内容重复、信息过载、标题空泛、缺少结论", italic=True, sz=Pt(9))

h1("一、全稿总览")
tbl(["维度","现状","评价"], [
    ["页数","26 页（含 5 张章节过渡页、1 张纯图页）","有效内容页约 19 张，项目介绍部分臃肿"],
    ["章节结构","01 团队 → 02 项目介绍 → 03 市场分析 → 04 商业模式 → 05 风险与前景","缺财务/融资章节；团队放在第 1 章不符合商业计划书叙事顺序"],
    ["数据规范","全部市场数据均无来源标注","商赛评审硬伤，需逐条补出处"],
    ["结论意识","市场分析 4 页全部只摆数据不下结论","每页需加结论条"],
], cw=[1.0, 2.8, 2.5])

h1("二、逐页诊断表")
pages = [
    ["1","循光栖物 BUSINESS PLAN（封面）","品牌名 + 团队署名","团队名写作循光筑物，与品牌循光栖物用字不一致；缺一句话定位","全幅主视觉封面：品牌名 + 一句话定位 + 团队/学校"],
    ["2","目录","5 个 PART：团队/项目介绍/市场分析/商业模式/风险与前景","缺财务与融资章节；团队列第 1 章叙事顺序颠倒","进度条式目录，建议 6 章：项目概述→产品→市场→商业模式→财务→风险"],
    ["3","01 团队 THE COMPANY AND TEAM","纯过渡页","章节顺序问题","章节页保留，可附本章要点预告"],
    ["4","团队成员","4 人(会计/会计/机械/会计)","无队长标识、无指导老师；技能结构与后文生物科学矛盾","成员卡片+能力拼图；如实补充或删除生物学背景表述"],
    ["5","02 项目介绍 PROJECT INTRODUCYION","纯过渡页","英文拼写错误：INTRODUCYION→INTRODUCTION","章节页，修正拼写"],
    ["6","项目简述","品牌定位/市场痛点/解决方案","准当代大学生漏字；与 P7/8/9 大面积重复；品牌口径不一致","痛点→方案→价值三段式单页"],
    ["7","我们是谁","品牌名释义+科学×艺术理念","文字墙无图无数据；与 P6 重复","与 P6 合并；理念做成关键词标签"],
    ["8","我们做什么","三大产品系列 9 个单品名","文字墙，无主次；与 P11/12 重复","三列产品系列卡片+代表产品图"],
    ["9","为什么是我们","三大优势+跨学科团队","与 P10/P21 三次重复；无证据支撑","删除本页，优势并入 P21"],
    ["10","核心亮点","商业模式/产品创新/跨学科团队","与多页重复；ACCA 队长与 P4 矛盾","删除或改为数据化投资亮点摘要"],
    ["11","核心产品一：拍立得系统","主机+相纸+贴纸三模块","信息过载(200字)；缺商业数据；命名混淆","左图右文+模块标注+参数/价格标签"],
    ["12","核心产品二：叙事八音盒","藏羚羊主题+设计亮点+隐藏互动","文字墙；缺定价；动物主题偏离植物定位","产品标注图+SKU信息；品牌口径统一"],
    ["13","(无标题，纯图片页)","仅1张图片","无标题无图注","补标题与图注；改为产品全家福页"],
    ["14","03 市场分析 MARKET ANALYSIS","纯过渡页","无明显问题","章节页保留"],
    ["15","宏观市场总览","1.3万亿→1.6万亿，5%增长","数据无来源；增速7.2%≠5%；无结论","图表+结论条+来源角标"],
    ["16","文创与科普细分赛道","校园文创痛点/科普趋势","数据无来源且偏旧；无结论","左痛点右机会对照+结论条"],
    ["17","拍立得市场复兴","三驱动力+专利窗口期","信息过载；专利表述过时(已2026)；全稿重复4次","图标化三卡+时间轴"],
    ["18","拍立得市场复兴(题文不符)","实际是用户画像","标题与内容完全不符；画像无调研支撑","改标题为目标用户画像；补调研数据"],
    ["19","04 商业模式 FANANCING PLAN","纯过渡页","英文拼写错误(FINANCING)；与主题错位","改为 BUSINESS MODEL"],
    ["20","核心逻辑","四步闭环：引流→共鸣→变现→反哺","成品变现应为产品变现；视觉混乱","环形闭环图，每步一行"],
    ["21","核心优势","差异化/轻资产/跨学科/专利","与 P9/10 三次重复；口语化","优势对比表(我们 vs 竞品)"],
    ["22","盈利来源","产品售卖/定制服务/内容沉淀","内容沉淀非收入项；无收入数字","收入结构图+毛利率；删非收入项"],
    ["23","05 风险与前景 STRATEGIC PLAN","纯过渡页","可接受","章节页保留"],
    ["24","风险","四风险各配对策","竞争风险写成机会；你统调残余口吻","风险×概率×影响×对策矩阵"],
    ["25","前景","窗口+路径+愿景","专利第4次重复；抒情过多；缺硬指标","三阶段路线图+量化里程碑"],
    ["26","携手共赢 THANKS YOU","致谢","语法错误(THANK YOU)；空泛；无CTA","愿景金句+联系方式/二维码"],
]
tbl(["页码","当前标题","当前内容摘要","当前存在的问题","推荐的页面形式"], pages, cw=[0.45, 1.3, 1.6, 2.0, 1.8])

h1("三、跨页重点问题清单")

h2("3.1 内容重复（最突出问题）")
tbl(["重复内容","出现位置","建议"], [
    ["相纸专利 2024 年底到期","P17、P21、P24、P25，共 4 次","保留 1 次，更新为已到期现状描述"],
    ["跨学科团队优势","P9、P10、P21，共 3 次","保留 1 次，与 P4 实际成员专业对齐"],
    ["科学 × 艺术品牌理念","P6-P10 区域反复出现","品牌页讲透一次即可"],
    ["4000 万在校生规模","P15、P18，共 2 次","保留 P15，P18 引用即可"],
    ["拍立得情绪价值","P11、P17，共 2 次","P11 讲产品，P17 讲市场，措辞区分"],
], cw=[2.0, 2.2, 3.0])

h2("3.2 信息过载")
para("P7、P8、P9（连续三页纯文字墙）、P11、P12（单页 200 字级）、P20（8 文本框 + 复杂线条）。P6-P13 共 8 页，建议压缩到 4-5 页。")

h2("3.3 标题空泛 / 题文不符")
bul("P18：标题拍立得市场复兴，内容是用户画像——全稿最严重的题文不符")
bul("P20 核心逻辑、P21 核心优势、P24 风险、P25 前景均为两字空泛标题，建议改为结论式标题")
bul("P13 无标题")

h2("3.4 缺少结论")
para("市场分析 P15-P18 四页全部只有数据陈列，没有所以怎样。每页底部应有一句结论，如高校文创同质化 = 循光栖物的差异化切口。")

h2("3.5 文字硬伤（错别字/语法/残留）")
tbl(["页码","问题","修正"], [
    ["1","循光筑物团队","循光栖物团队"],
    ["5","PROJECT INTRODUCYION","PROJECT INTRODUCTION"],
    ["6","准当代大学生","瞄准当代大学生"],
    ["19","FANANCING PLAN","BUSINESS MODEL"],
    ["20","成品变现","产品变现"],
    ["22","降　　　低获客成本","删除多余空格"],
    ["24","你统一调度","队长统一调度"],
    ["26","THANKS YOU","THANK YOU"],
], cw=[0.6, 2.4, 3.6])

h2("3.6 数据与逻辑矛盾")
bul("P15：1.3万亿→1.6万亿与年均5%数学不符（实为约7.2%）")
bul("P15/P17：所有数据无来源；专利将于2024年底到期在2026年已过时")
bul("P10：队长ACCA会员 vs P4大一会计学专业，不可同时成立")
bul("P9/P10 宣称含生物科学专业，但 P4 名单中无生物背景成员")
bul("P6生物科普 vs P7植物主题 vs P12藏羚羊——品牌口径需统一为自然/生物")
bul("P24竞争风险写的是机遇而非风险")
bul("全稿无财务数据：无定价/成本/毛利/收入预测/融资需求")

h1("四、改造建议（结构层面）")
para("建议从 26 页压缩至 18-20 页：")
bul("合并：P6-P10 五页 → 2 页（项目概述 + 品牌与产品矩阵）")
bul("删除：P9、P10（内容并入 P21 与团队页）")
bul("补齐：新增财务与融资 1-2 页（定价表、成本结构、营收预测、资金用途）")
bul("改写：P15-P18 市场页全部改为结论先行 + 数据佐证 + 来源角标")
bul("修正：按 3.5-3.6 清单逐项修复错别字、矛盾与过时表述")

h1("附录：关于无法在硬盘里新建文件的诊断")
para("本次写入 D:\\cc\\商赛 失败的原因：")
bul("Codex 桌面沙箱默认只允许写入工作区目录。D 盘路径不在 writable_roots 白名单内，被安全策略拦截。")
bul("这与用户在文件资源管理器里遇到的问题是不同层面的——沙箱限制仅影响 Codex 内部工具调用。")
para("如果你在 Windows 资源管理器中也无法新建文件，请检查：")
bul("右键 D:\\cc 文件夹 → 属性 → 安全 → 当前账户是否有写入权限")
bul("确认文件夹没有被意外设为只读（右键 → 属性 → 取消只读复选框）")
bul("检查杀毒软件/安全策略是否拦截了文件创建操作")
bul("在 D 盘根目录尝试新建文件夹，判断是全局 D 盘问题还是仅 cc 子目录的问题")

doc.save(DEST)
print("OK -> " + DEST)