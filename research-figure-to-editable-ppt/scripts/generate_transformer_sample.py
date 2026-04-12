import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1600
HEIGHT = 900


def load_font(size: int, bold: bool = False):
    candidates = []
    if bold:
        candidates.extend(
            [
                "C:/Windows/Fonts/arialbd.ttf",
                "C:/Windows/Fonts/segoeuib.ttf",
                "C:/Windows/Fonts/calibrib.ttf",
            ]
        )
    candidates.extend(
        [
            "C:/Windows/Fonts/arial.ttf",
            "C:/Windows/Fonts/segoeui.ttf",
            "C:/Windows/Fonts/calibri.ttf",
        ]
    )
    for path in candidates:
        try:
            return ImageFont.truetype(path, size=size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw_centered_text(draw: ImageDraw.ImageDraw, box, text, font, fill):
    left, top, right, bottom = box
    lines = text.split("\n")
    line_boxes = [draw.textbbox((0, 0), line, font=font) for line in lines]
    total_height = sum((b[3] - b[1]) for b in line_boxes) + max(0, len(lines) - 1) * 6
    y = top + (bottom - top - total_height) / 2
    for line, bbox in zip(lines, line_boxes):
        width = bbox[2] - bbox[0]
        height = bbox[3] - bbox[1]
        x = left + (right - left - width) / 2
        draw.text((x, y), line, font=font, fill=fill)
        y += height + 6


def rounded_box(draw, box, fill, outline, radius=18, width=3):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def arrow(draw, start, end, fill, width=6, head=18):
    draw.line([start, end], fill=fill, width=width)
    x1, y1 = start
    x2, y2 = end
    if x1 == x2 and y1 == y2:
        return
    if abs(x2 - x1) > abs(y2 - y1):
        if x2 > x1:
            points = [(x2, y2), (x2 - head, y2 - head / 2), (x2 - head, y2 + head / 2)]
        else:
            points = [(x2, y2), (x2 + head, y2 - head / 2), (x2 + head, y2 + head / 2)]
    else:
        if y2 > y1:
            points = [(x2, y2), (x2 - head / 2, y2 - head), (x2 + head / 2, y2 - head)]
        else:
            points = [(x2, y2), (x2 - head / 2, y2 + head), (x2 + head / 2, y2 + head)]
    draw.polygon(points, fill=fill)


def build_sample(out_path: Path):
    image = Image.new("RGB", (WIDTH, HEIGHT), (248, 248, 246))
    draw = ImageDraw.Draw(image)

    title_font = load_font(34, bold=True)
    label_font = load_font(22)
    block_font = load_font(24, bold=True)
    small_font = load_font(18)

    draw_centered_text(draw, (0, 20, WIDTH, 70), "Transformer Architecture Demo", title_font, (30, 30, 30))

    # Input branch
    rounded_box(draw, (50, 180, 235, 250), (255, 236, 214), (210, 160, 110))
    draw_centered_text(draw, (50, 180, 235, 250), "Input\nEmbedding", block_font, (40, 40, 40))

    rounded_box(draw, (50, 710, 235, 780), (255, 243, 208), (208, 181, 97))
    draw_centered_text(draw, (50, 710, 235, 780), "Positional\nEncoding", block_font, (40, 40, 40))

    rounded_box(draw, (1290, 180, 1465, 250), (220, 246, 230), (112, 174, 140))
    draw_centered_text(draw, (1290, 180, 1465, 250), "Linear", block_font, (40, 40, 40))

    rounded_box(draw, (1290, 300, 1465, 370), (220, 246, 230), (112, 174, 140))
    draw_centered_text(draw, (1290, 300, 1465, 370), "Softmax", block_font, (40, 40, 40))

    rounded_box(draw, (1290, 455, 1465, 525), (255, 236, 214), (210, 160, 110))
    draw_centered_text(draw, (1290, 455, 1465, 525), "Output\nEmbedding", block_font, (40, 40, 40))

    rounded_box(draw, (1290, 710, 1465, 780), (255, 243, 208), (208, 181, 97))
    draw_centered_text(draw, (1290, 710, 1465, 780), "Positional\nEncoding", block_font, (40, 40, 40))

    # Encoder
    rounded_box(draw, (280, 130, 690, 790), (255, 233, 214), (224, 152, 95), radius=26, width=4)
    draw_centered_text(draw, (280, 88, 690, 128), "Encoder xN", title_font, (100, 65, 32))
    encoder_blocks = [
        ((330, 210, 640, 290), "Multi-Head\nSelf-Attention"),
        ((330, 320, 640, 390), "Add & Norm"),
        ((330, 430, 640, 510), "Feed Forward"),
        ((330, 540, 640, 610), "Add & Norm"),
    ]
    for box, text in encoder_blocks:
        rounded_box(draw, box, (255, 250, 245), (205, 160, 122), radius=20, width=3)
        draw_centered_text(draw, box, text, block_font, (45, 45, 45))

    # Decoder
    rounded_box(draw, (820, 130, 1230, 790), (219, 234, 255), (95, 145, 214), radius=26, width=4)
    draw_centered_text(draw, (820, 88, 1230, 128), "Decoder xN", title_font, (45, 82, 138))
    decoder_blocks = [
        ((870, 190, 1180, 265), "Masked Multi-Head\nAttention"),
        ((870, 295, 1180, 360), "Add & Norm"),
        ((870, 390, 1180, 465), "Cross Attention"),
        ((870, 495, 1180, 560), "Add & Norm"),
        ((870, 590, 1180, 665), "Feed Forward"),
        ((870, 690, 1180, 755), "Add & Norm"),
    ]
    for box, text in decoder_blocks:
        rounded_box(draw, box, (247, 252, 255), (135, 176, 229), radius=20, width=3)
        draw_centered_text(draw, box, text, block_font, (45, 45, 45))

    # Arrow flow
    arrow(draw, (235, 215), (280, 215), (45, 45, 45))
    arrow(draw, (235, 745), (280, 745), (45, 45, 45))
    arrow(draw, (1230, 430), (1290, 215), (45, 45, 45))
    arrow(draw, (1465, 215), (1495, 215), (45, 45, 45))
    arrow(draw, (1465, 490), (1230, 490), (45, 45, 45))
    arrow(draw, (1465, 745), (1230, 745), (45, 45, 45))
    arrow(draw, (690, 430), (870, 430), (45, 45, 45))
    arrow(draw, (1230, 330), (1290, 330), (45, 45, 45))

    draw.text((1495, 198), "Predicted Tokens", font=label_font, fill=(35, 35, 35))
    draw.text((120, 805), "Shifted Right", font=small_font, fill=(75, 75, 75))
    draw.text((430, 810), "Residual path and repeated blocks", font=small_font, fill=(90, 90, 90))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(out_path)
    print(f"Saved sample image to {out_path}")


def main():
    parser = argparse.ArgumentParser(description="Generate a public transformer-style architecture figure.")
    parser.add_argument("--out", required=True, help="Path to the output PNG")
    args = parser.parse_args()
    build_sample(Path(args.out))


if __name__ == "__main__":
    main()
