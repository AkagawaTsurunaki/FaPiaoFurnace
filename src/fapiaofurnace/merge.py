
import os
import platform
from typing import Literal
from PIL import Image, ImageDraw, ImageFont

from fapiaofurnace.layout import best_layout
from fapiaofurnace.pdf import pdf_to_png


def create_a4_bg(orientation: Literal["horizontal", 'vertical'], dpi: int = 300):
    a4_width = int(8.27 * dpi)
    a4_height = int(11.7 * dpi)

    if orientation == "horizontal":
        return Image.new('RGB', (a4_height, a4_width), (255, 255, 255))
    elif orientation == "vertical":
        return Image.new('RGB', (a4_width, a4_height), (255, 255, 255))
    else:
        raise NotImplementedError(
            f"Unknown orientation of A4 paper: {orientation}")


def get_cross_platform_font(size):
    system_fonts = {
        'Windows': ['msyh.ttc', 'simhei.ttf', 'simsun.ttc'],
        'Darwin': ['PingFang.ttc', 'STHeiti Light.ttc'],
        'Linux': ['wqy-microhei.ttc', 'NotoSansCJK-Regular.ttc']
    }
    
    current_system = platform.system()
    font_list = system_fonts.get(current_system, [])

    for font_name in font_list:
        try:
            return ImageFont.truetype(font_name, size)
        except OSError:
            continue
    
    try:
        return ImageFont.load_default(size)
    except AttributeError:
        return ImageFont.load_default()


def draw_text(img, pos, text):
    font = get_cross_platform_font(60)
    img_draw = ImageDraw.Draw(img)
    img_draw.text(pos, text, fill=(255, 0, 0), font=font)


def merge_images_to_a4(payment_img_path: str, fapiao_img_path: str, output_path: str, desc: str | None = None, dpi: int = 300):
    """
    将支付记录和发票图片合并到A4纸上

    Args:
        payment_img_path: 支付记录图片路径
        fapiao_img_path: 发票图片路径
        output_path: 输出图片路径
        dpi: 输出分辨率（默认300dpi）
    """
    try:
        if not os.path.exists(payment_img_path):
            raise FileNotFoundError(f"支付记录图片不存在: {payment_img_path}")
        if not os.path.exists(fapiao_img_path):
            raise FileNotFoundError(f"发票图片不存在: {fapiao_img_path}")
        
        fapiao_img = None
        if fapiao_img_path.lower().endswith(".pdf"):
            fapiao_img = pdf_to_png(fapiao_img_path, dpi)
        if fapiao_img is None:
            raise ValueError("处理发票 PDF 时出错: fapiao_img is None")

        payment_img = Image.open(payment_img_path)

        bg = create_a4_bg("horizontal")
        layout = best_layout(bg.size, fapiao_img.size, payment_img.size)

        payment_img = payment_img.resize(
            layout.img2_size,
            Image.Resampling.LANCZOS
        )
        fapiao_img = fapiao_img.resize(
            layout.img1_size,
            Image.Resampling.LANCZOS
        )

        bg.paste(fapiao_img, layout.img1_pos)
        bg.paste(payment_img, layout.img2_pos)

        if desc:
            draw_text(bg, layout.desc_pos, desc)

        bg.save(output_path, 'PNG')
        print(f"合并输出 PNG 图像: {output_path}")

        output_path = output_path[:-3] + "pdf"
        bg.save(output_path, "PDF")
        print(f"合并输出 PDF 文件: {output_path}")

    except Exception as e:
        print(f"处理过程中出错: {e}")
        raise
