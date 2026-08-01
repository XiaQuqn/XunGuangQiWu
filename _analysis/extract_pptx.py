"""Extract structured content from the old PPTX for analysis (read-only)."""
import json
import sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

SRC = r"D:\cc\商赛\循光栖物（最终版）.pptx"


def shape_text(shape):
    if not shape.has_text_frame:
        return ""
    lines = []
    for para in shape.text_frame.paragraphs:
        text = "".join(run.text for run in para.runs).strip()
        if text:
            lines.append("  " * para.level + text)
    return "\n".join(lines)


def walk_shapes(shapes, depth=0):
    out = []
    for shape in shapes:
        info = {"type": str(shape.shape_type), "depth": depth}
        if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            info["kind"] = "group"
            info["children"] = walk_shapes(shape.shapes, depth + 1)
            out.append(info)
            continue
        if getattr(shape, "is_placeholder", False):
            try:
                info["placeholder"] = str(shape.placeholder_format.type)
            except Exception:
                pass
        if shape.has_text_frame:
            t = shape_text(shape)
            if t:
                info["text"] = t
        if shape.has_table:
            rows = []
            for row in shape.table.rows:
                rows.append([cell.text.strip() for cell in row.cells])
            info["table"] = rows
        if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            info["kind"] = "picture"
        if shape.has_chart:
            chart = shape.chart
            series = []
            try:
                for s in chart.plots[0].series:
                    series.append({"name": s.name, "values": list(s.values)})
                cats = list(chart.plots[0].categories)
            except Exception:
                cats = []
            info["chart"] = {"type": str(chart.chart_type), "categories": cats, "series": series}
        out.append(info)
    return out


prs = Presentation(SRC)
slides = []
for idx, slide in enumerate(prs.slides, 1):
    entry = {"slide": idx, "layout": slide.slide_layout.name}
    title = None
    if slide.shapes.title is not None:
        title = slide.shapes.title.text.strip()
    entry["title_placeholder"] = title
    entry["shapes"] = walk_shapes(slide.shapes)
    if slide.has_notes_slide:
        notes = slide.notes_slide.notes_text_frame.text.strip()
        if notes:
            entry["notes"] = notes
    slides.append(entry)

out_path = sys.argv[1] if len(sys.argv) > 1 else "_analysis/pptx_content.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump({"slide_count": len(prs.slides), "slides": slides}, f, ensure_ascii=False, indent=1)
print("slides=%d -> %s" % (len(prs.slides), out_path))
