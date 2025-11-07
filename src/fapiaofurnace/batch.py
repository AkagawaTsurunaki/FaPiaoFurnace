import os

from fapiaofurnace.merge import merge_images_to_a4


def analyse_folder(folder: str):
    assert os.path.exists(folder), f"路径不存在：{folder}"
    assert os.path.isdir(folder), f"该不是一个目录：{folder}"
    for dirpath, dirnames, filenames in os.walk(folder):
        fapiao_path = None
        payment_path = None
        for filename in filenames:
            if filename.lower().endswith(".pdf"):
                fapiao_path = os.path.abspath(os.path.join(dirpath, filename))
            if filename.lower().endswith("png") or filename.lower().endswith("jpg"):
                payment_path = os.path.abspath(os.path.join(dirpath, filename))
                
        if fapiao_path is None:
            print(f"没有找到发票的 PDF 文件（.pdf），跳过这个目录：{os.path.abspath(dirpath)}")
            continue
        
        if payment_path is None:
            print(f"没有找到支付记录的图像文件（.jpg 或 .png），跳过这个目录：{os.path.abspath(dirpath)}")         
            continue   
        dirname = dirpath.replace("\\", "/").split("/")[-1]
        output_path = os.path.abspath(os.path.join(dirpath, f"合并_{dirname}.png"))
        merge_images_to_a4(payment_path, fapiao_path, output_path, None)