import argparse
import os
from fapiaofurnace.batch import analyse_folder
from fapiaofurnace.merge import merge_images_to_a4

cwd = os.getcwd()
parser = argparse.ArgumentParser(description="将支付记录和发票图片合并到A4纸上")
subparsers = parser.add_subparsers(dest="command", help="可用的子命令", required=True)

parser_scan = subparsers.add_parser("scan", help="递归扫描文件夹并生成合成")
parser_scan.add_argument("-d", "--directory", type=str, help="要扫描的文件夹路径", default=cwd)

parser_merge = subparsers.add_parser("merge", help="将支付记录和发票图片合并到A4纸上")
parser_merge.add_argument("-p", "--payment", type=str, required=True, help="支付记录图片路径")
parser_merge.add_argument("-f", "--fapiao", type=str, required=True, help="发票 PDF 路径")
parser_merge.add_argument("-d", "--description", type=str, required=False, help="（可选）补充的文字信息")

dirname = cwd.replace("\\", "/").split("/")[-1]
output_path = os.path.abspath(os.path.join(cwd, f"合并_{dirname}.png"))
parser_merge.add_argument("-o", "--output", type=str, required=False, default=output_path, help="合并截图输出路径，PDF会自动生成在同一目录下")

args = parser.parse_args()

def main():
    if args.command == "scan":
        analyse_folder(args.directory)
    elif args.command == "merge":
        merge_images_to_a4(args.payment, args.fapiao, args.output, args.description)

if __name__ == "__main__":
    main()