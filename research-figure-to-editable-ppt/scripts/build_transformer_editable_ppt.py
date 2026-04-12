import argparse
import json
import math
from pathlib import Path

from PIL import Image
from rapidocr_onnxruntime import RapidOCR
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


IMG_W = 1600
IMG_H = 900


def px_to_in(value: float) -> float:
    return value / 100.0


def rgb(values):
    return RGBColor(*values)


def add_box(slide, x, y, w, h, fill_rgb, line_rgb, radius="rounded", line_width=1.8):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius == "rounded" else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(
        shape_type,
        Inches(px_to_in(x)),
        Inches(px_to_in(y)),
        Inches(px_to_in(w)),
        Inches(px_to_in(h)),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill_rgb)
    shape.line.color.rgb = rgb(line_rgb)
    shape.line.width = Pt(line_width)
    return shape


def add_text(slide, x, y, w, h, text, font_size=16, bold=False, color=(35, 35, 35)):
    box = slide.shapes.add_textbox(
        Inches(px_to_in(x)),
        Inches(px_to_in(y)),
        Inches(px_to_in(w)),
        Inches(px_to_in(h)),
    )
    box.fill.background()
    box.line.fill.background()
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    para = tf.paragraphs[0]
    para.alignment = PP_ALIGN.CENTER
    run = para.add_run()
    run.text = text
    run.font.name = "Arial"
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = rgb(color)
    return box


def add_line(slide, start, end, color=(40, 40, 40), width=2.0):
    conn = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT,
        Inches(px_to_in(start[0])),
        Inches(px_to_in(start[1])),
        Inches(px_to_in(end[0])),
        Inches(px_to_in(end[1])),
    )
    conn.line.color.rgb = rgb(color)
    conn.line.width = Pt(width)
    return conn


def add_arrowhead(slide, x, y, angle_deg, size=18, fill_rgb=(40, 40, 40)):
    tri = slide.shapes.add_shape(
        MSO_SHAPE.ISOSCELES_TRIANGLE,
        Inches(px_to_in(x - size / 2)),
        Inches(px_to_in(y - size / 2)),
        Inches(px_to_in(size)),
        Inches(px_to_in(size)),
    )
    tri.fill.solid()
    tri.fill.fore_color.rgb = rgb(fill_rgb)
    tri.line.color.rgb = rgb(fill_rgb)
    tri.rotation = angle_deg
    return tri


def add_arrow(slide, start, end, color=(40, 40, 40), width=2.2, head=18):
    add_line(slide, start, end, color=color, width=width)
    x1, y1 = start
    x2, y2 = end
    angle = (math.degrees(math.atan2(y2 - y1, x2 - x1)) + 90.0) % 360.0
    add_arrowhead(slide, x2, y2, angle_deg=angle, size=head, fill_rgb=color)


def run_ocr(image_path: Path):
    engine = RapidOCR()
    result, _ = engine(str(image_path))
    items = []
    for box, text, score in result or []:
        xs = [point[0] for point in box]
        ys = [point[1] for point in box]
        items.append(
            {
                "text": " ".join(text.split()),
                "score": round(float(score), 4),
                "x": float(min(xs)),
                "y": float(min(ys)),
                "w": float(max(xs) - min(xs)),
                "h": float(max(ys) - min(ys)),
            }
        )
    return items


def build_reconstruction_slide(slide):
    add_text(slide, 0, 18, 1600, 40, "Transformer Architecture Demo", font_size=24, bold=True)

    add_box(slide, 50, 180, 185, 70, (255, 236, 214), (210, 160, 110))
    add_text(slide, 50, 184, 185, 62, "Input\nEmbedding", font_size=18, bold=True)

    add_box(slide, 50, 710, 185, 70, (255, 243, 208), (208, 181, 97))
    add_text(slide, 50, 714, 185, 62, "Positional\nEncoding", font_size=18, bold=True)

    add_box(slide, 280, 130, 410, 660, (255, 233, 214), (224, 152, 95))
    add_text(slide, 280, 88, 410, 36, "Encoder xN", font_size=24, bold=True, color=(100, 65, 32))

    encoder_blocks = [
        (330, 210, 310, 80, "Multi-Head\nSelf-Attention"),
        (330, 320, 310, 70, "Add & Norm"),
        (330, 430, 310, 80, "Feed Forward"),
        (330, 540, 310, 70, "Add & Norm"),
    ]
    for x, y, w, h, label in encoder_blocks:
        add_box(slide, x, y, w, h, (255, 250, 245), (205, 160, 122))
        add_text(slide, x, y + 4, w, h - 8, label, font_size=18, bold=True)

    add_box(slide, 820, 130, 410, 660, (219, 234, 255), (95, 145, 214))
    add_text(slide, 820, 88, 410, 36, "Decoder xN", font_size=24, bold=True, color=(45, 82, 138))

    decoder_blocks = [
        (870, 190, 310, 75, "Masked Multi-Head\nAttention"),
        (870, 295, 310, 65, "Add & Norm"),
        (870, 390, 310, 75, "Cross Attention"),
        (870, 495, 310, 65, "Add & Norm"),
        (870, 590, 310, 75, "Feed Forward"),
        (870, 690, 310, 65, "Add & Norm"),
    ]
    for x, y, w, h, label in decoder_blocks:
        add_box(slide, x, y, w, h, (247, 252, 255), (135, 176, 229))
        add_text(slide, x, y + 4, w, h - 8, label, font_size=18, bold=True)

    add_box(slide, 1290, 180, 175, 70, (220, 246, 230), (112, 174, 140))
    add_text(slide, 1290, 190, 175, 50, "Linear", font_size=20, bold=True)

    add_box(slide, 1290, 300, 175, 70, (220, 246, 230), (112, 174, 140))
    add_text(slide, 1290, 310, 175, 50, "Softmax", font_size=20, bold=True)

    add_box(slide, 1290, 455, 175, 70, (255, 236, 214), (210, 160, 110))
    add_text(slide, 1290, 462, 175, 56, "Output\nEmbedding", font_size=18, bold=True)

    add_box(slide, 1290, 710, 175, 70, (255, 243, 208), (208, 181, 97))
    add_text(slide, 1290, 717, 175, 56, "Positional\nEncoding", font_size=18, bold=True)

    add_arrow(slide, (235, 215), (280, 215))
    add_arrow(slide, (235, 745), (280, 745))
    add_arrow(slide, (690, 430), (870, 430))
    add_arrow(slide, (1230, 330), (1290, 330))
    add_arrow(slide, (1230, 430), (1290, 215))
    add_arrow(slide, (1465, 490), (1230, 490))
    add_arrow(slide, (1465, 745), (1230, 745))
    add_arrow(slide, (1465, 215), (1495, 215))

    add_text(slide, 1495, 194, 92, 40, "Predicted\nTokens", font_size=12)
    add_text(slide, 102, 800, 90, 24, "Shifted Right", font_size=12)
    add_text(slide, 365, 800, 260, 24, "Residual path and repeated blocks", font_size=12, color=(90, 90, 90))


def build_reference_slide(slide, image_path: Path):
    slide.shapes.add_picture(
        str(image_path),
        0,
        0,
        width=Inches(px_to_in(IMG_W)),
        height=Inches(px_to_in(IMG_H)),
    )


def export_preview(pptx_path: Path, preview_path: Path):
    try:
        import pythoncom
        import win32com.client

        pythoncom.CoInitialize()
        app = win32com.client.DispatchEx("PowerPoint.Application")
        app.Visible = 1
        presentation = app.Presentations.Open(str(pptx_path), WithWindow=False)
        presentation.Slides(1).Export(str(preview_path), "PNG")
        presentation.Close()
        app.Quit()
        return True
    except Exception as exc:
        print(f"Preview export skipped: {exc}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Build an editable PPT demo from a transformer-style figure.")
    parser.add_argument("--image", required=True, help="Path to the input image")
    parser.add_argument("--out", required=True, help="Path to the output PPTX")
    parser.add_argument("--preview", help="Optional preview PNG path")
    parser.add_argument("--ocr-json", help="Optional OCR JSON path")
    args = parser.parse_args()

    image_path = Path(args.image)
    out_path = Path(args.out)
    preview_path = Path(args.preview) if args.preview else None
    ocr_json_path = Path(args.ocr_json) if args.ocr_json else None

    with Image.open(image_path) as image:
        width, height = image.size
    if (width, height) != (IMG_W, IMG_H):
        raise ValueError(f"Expected image size {(IMG_W, IMG_H)}, got {(width, height)}")

    ocr_items = run_ocr(image_path)
    if ocr_json_path:
        ocr_json_path.parent.mkdir(parents=True, exist_ok=True)
        ocr_json_path.write_text(json.dumps(ocr_items, ensure_ascii=False, indent=2), encoding="utf-8")

    prs = Presentation()
    prs.slide_width = Inches(px_to_in(IMG_W))
    prs.slide_height = Inches(px_to_in(IMG_H))

    slide1 = prs.slides.add_slide(prs.slide_layouts[6])
    build_reconstruction_slide(slide1)

    slide2 = prs.slides.add_slide(prs.slide_layouts[6])
    build_reference_slide(slide2, image_path)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))

    if preview_path:
        preview_path.parent.mkdir(parents=True, exist_ok=True)
        export_preview(out_path, preview_path)

    print(f"Saved PPTX to {out_path}")
    if preview_path:
        print(f"Preview target: {preview_path}")
    if ocr_json_path:
        print(f"OCR JSON: {ocr_json_path}")


if __name__ == "__main__":
    main()
