from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os

from PIL import Image


# 🎨 HEX → RGB
def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return RGBColor(int(hex_color[0:2], 16),
                    int(hex_color[2:4], 16),
                    int(hex_color[4:6], 16))


# 💧 WATERMARK FADE FUNCTION
def make_transparent(input_path, output_path, opacity=0.08):
    img = Image.open(input_path).convert("RGBA")

    alpha = img.split()[3]
    alpha = alpha.point(lambda p: int(p * opacity))
    img.putalpha(alpha)

    img.save(output_path)


def create_ppt(mcqs, h1, h2, logo_path=None,
               header_color="#e66e0a",
               h1_color="#ffffff",
               h2_color="#ffff00"):

    prs = Presentation()

    # 🎯 YouTube size
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    for i, item in enumerate(mcqs):

        slide = prs.slides.add_slide(prs.slide_layouts[6])

        # 🎨 Background
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(245, 245, 245)

        # 🟧 Header
        header = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0), Inches(0),
            prs.slide_width,
            Inches(1.2)
        )
        header.fill.solid()
        header.fill.fore_color.rgb = hex_to_rgb(header_color)
        header.line.fill.background()

        # 🔵 HEADER LOGO (WHITE CIRCLE)
        if logo_path and os.path.exists(logo_path):

            circle_bg = slide.shapes.add_shape(
                MSO_SHAPE.OVAL,
                Inches(0.3),
                Inches(0.15),
                Inches(1),
                Inches(1)
            )
            circle_bg.fill.solid()
            circle_bg.fill.fore_color.rgb = RGBColor(255, 255, 255)
            circle_bg.line.fill.background()

            slide.shapes.add_picture(
                logo_path,
                Inches(0.35),
                Inches(0.2),
                height=Inches(0.9)
            )

        # 📝 HEADER TEXT
        title_box = slide.shapes.add_textbox(
            Inches(1.6), Inches(0.2), Inches(9.5), Inches(0.6)
        )
        tf = title_box.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = h1
        p.font.size = Pt(30)
        p.font.bold = True
        p.font.color.rgb = hex_to_rgb(h1_color)

        p2 = tf.add_paragraph()
        p2.text = h2
        p2.font.size = Pt(20)
        p2.font.bold = True
        p2.font.color.rgb = hex_to_rgb(h2_color)

        # 💧 WATERMARK (AUTO FADE 🔥)
        if logo_path and os.path.exists(logo_path):

            wm_path = "uploads/watermark.png"

            # 🔥 auto fade (8% opacity)
            make_transparent(logo_path, wm_path, opacity=0.08)

            slide.shapes.add_picture(
                wm_path,
                Inches(3.3),
                Inches(1.5),
                height=Inches(4.5)
            )

        # ❓ QUESTION
        q_box = slide.shapes.add_textbox(
            Inches(1.8), Inches(1.8), Inches(9.5), Inches(2.5)
        )
        tf2 = q_box.text_frame
        tf2.word_wrap = True

        p_q = tf2.paragraphs[0]
        p_q.text = f"{i+1}. {item['question']}"
        p_q.font.size = Pt(34)
        p_q.font.bold = True
        p_q.font.color.rgb = RGBColor(0, 0, 0)

        # 🔵 OPTIONS
        opt_box = slide.shapes.add_textbox(
            Inches(2.2), Inches(3.2), Inches(8.5), Inches(3)
        )
        tf3 = opt_box.text_frame
        tf3.word_wrap = True

        for opt in item['options']:
            p_opt = tf3.add_paragraph()
            p_opt.text = opt
            p_opt.font.size = Pt(30)
            p_opt.font.bold = True
            p_opt.font.color.rgb = RGBColor(0, 102, 204)
            p_opt.space_after = Pt(2)

        # 🔻 FOOTER LOGO (WHITE CIRCLE)
        if logo_path and os.path.exists(logo_path):

            circle_bg2 = slide.shapes.add_shape(
                MSO_SHAPE.OVAL,
                Inches(11.8),
                Inches(6.1),
                Inches(0.8),
                Inches(0.8)
            )
            circle_bg2.fill.solid()
            circle_bg2.fill.fore_color.rgb = RGBColor(255, 255, 255)
            circle_bg2.line.fill.background()

            slide.shapes.add_picture(
                logo_path,
                Inches(11.85),
                Inches(6.15),
                height=Inches(0.7)
            )

    prs.save("output/output.pptx")


def convert_to_pdf():
    os.system("libreoffice --headless --convert-to pdf output/output.pptx --outdir output")