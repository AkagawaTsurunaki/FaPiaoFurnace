from pdf2image import pdf2image


def pdf_to_png(path: str, dpi: int = 300):
    fapiao_images = pdf2image.convert_from_path(path, dpi=dpi)
    if len(fapiao_images) > 1:
        raise NotImplementedError("暂不支持多页 PDF 发票")
    if len(fapiao_images) == 0:
        raise NotImplementedError("无法从 PDF 中提取图片")
    fapiao_image = fapiao_images[0]
    return fapiao_image
