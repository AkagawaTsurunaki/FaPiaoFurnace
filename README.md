# FaPiao Furnace

给定发票 PDF 文件和支付记录图片，自动计算布局并合并到 A4 纸大小的图片和 PDF 上。

## 安装

如果您的计算机上已经安装了 `uv` 管理器，可以使用此命令进行安装：

```shell
uv tool install git+https://github.com/AkagawaTsurunaki/FaPiaoFurnace
```

想要卸载此程序，请运行：

```shell
uv tool uninstall fapiaofurnace
```

## 用法

处理单张支付记录图片和单张发票文件。

```shell
fapiaofurnace merge -p "path/to/your/payment.png" -f "path/to/your/fapiao.pdf" -o "path/to/your/output.png"
```

`-p` （必要）支付记录图片，必须是**竖版**图片，例如手机上的截图。

`-f` （必要）发票 PDF 文件，仅支持 PDF 格式，必须是**横板**布局。

`-o` （可选）合并图片的输出路径，如果不指定参数默认是运行命令时的当前工作路径（current working directory）。

`-d` （可选）对本次交易的补充描述，例如：因满减实付114元。默认使用红色字体。

批量处理支付记录和发票文件。

```shell
fapiaofurnace scan -d "path/to/your/folder"
```

`-d` （可选）要进行批量处理的目录路径，程序会递归遍历该目录下的所有子目录，且**任一子目录只能包含单张支付记录图片和单张发票文件**，否则程序会报错。如果不指定参数默认是运行命令时的当前工作路径（current working directory）。
