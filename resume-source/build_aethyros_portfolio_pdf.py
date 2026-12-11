#!/usr/bin/env python3
"""Build the Aethyros portfolio PDF from the supplied LinkedIn post and screenshot."""
from pathlib import Path
import sys

from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

from build_infosec_resume_pdf import H, INK, LM, MUTED, RIGHT_X, W
from build_infosec_resume_pdf import draw_rich_lines, draw_rule, register_fonts, wrap_segments


SOURCE = Path(__file__).resolve().parent
STATIC = SOURCE.parent / "static"
SITE = "https://aethyros.com/"
GITHUB = "https://github.com/mahmoud0x01/Aethyros"
GITHUB_SHORT = "https://lnkd.in/d-mS-a-9"
LINK_INK = (0.10, 0.26, 0.37)


def build(output_dir):
    register_fonts()
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / "Mahmoud_Ouf_Portfolio_Aethyros.pdf"
    pdf = canvas.Canvas(str(output), pagesize=(W, H))
    pdf.setTitle("Aethyros | Mahmoud Ouf Portfolio")
    pdf.setAuthor("Mahmoud Ouf")

    y = H - 53
    pdf.setFillColorRGB(*INK)
    pdf.setFont("LSB", 29)
    pdf.drawString(LM, y, "Aethyros")
    pdf.setFillColorRGB(*MUTED)
    pdf.setFont("LS", 11)
    pdf.drawRightString(RIGHT_X, y + 2, "Mahmoud Ouf")
    draw_rule(pdf, y - 13)

    y -= 32
    pdf.setFillColorRGB(*MUTED)
    pdf.setFont("LSB", 10)
    pdf.drawString(LM, y, "LinkedIn launch post")

    text_size = 11
    line_height = 13.5
    width = RIGHT_X - LM
    y -= 18
    for line in (SOURCE / "aethyros-linkedin-post.txt").read_text(encoding="utf-8").splitlines():
        if not line:
            y -= 6
            continue
        prefix, separator, label = line.partition("https://")
        spans = [(prefix, "LS", INK, None)]
        if separator:
            label = separator + label
            spans.append((label, "LS", LINK_INK, GITHUB if label == GITHUB_SHORT else SITE))
        lines = wrap_segments(spans, text_size, width)
        y = draw_rich_lines(pdf, LM, y, lines, text_size, line_height) - line_height

    image = ImageReader(str(STATIC / "images/projects/aethyros.png"))
    image_width, image_height = image.getSize()
    display_height = width * image_height / image_width
    image_bottom = y - 5 - display_height
    if image_bottom < 51:
        raise RuntimeError(f"Portfolio screenshot extends past the page margin: {image_bottom:.2f} pt")
    pdf.drawImage(image, LM, image_bottom, width=width, height=display_height)
    pdf.setFillColorRGB(*MUTED)
    pdf.setFont("LS", 9.5)
    pdf.drawString(LM, image_bottom - 13, "Aethyros desktop app")
    pdf.save()
    print(output)


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else STATIC)
