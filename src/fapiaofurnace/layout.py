'''
优化布局的核心算法
假定一张竖版支付记录和横板发票，那么最优布局是竖版支付记录占满右半部，发票占满左半部分
Copyright AkagawaTsurunaki
'''

from dataclasses import dataclass
import math
from typing import Literal, Tuple


@dataclass
class Layout:
    orientation: Literal["horizontal", 'vertical']
    img1_size: Tuple[int, int]
    img1_pos: Tuple[int, int]
    img2_size: Tuple[int, int]
    img2_pos: Tuple[int, int]
    desc_pos: Tuple[int, int]


def best_layout(bg_size: Tuple[int, int], img_size1: Tuple[int, int], img_size2: Tuple[int, int]):
    """
    获取两张图片的最佳布局

    Args:
        bg_size (Tuple[int, int]): 一定是横矩形，例如横板 A4 纸
        img_size1 (Tuple[int, int]): 一定是横矩形
        img_size2 (Tuple[int, int]): 一定是竖矩形

    Returns:
        Layout: 布局对象
    """
    W, H, w1, h1, w2, h2 = bg_size[0], bg_size[1], img_size1[0], img_size1[1], img_size2[0], img_size2[1]
    k2 = H / h2
    k1 = (W - k2 * w2) / w1

    return Layout(orientation='horizontal',
                  img1_size=(math.floor(w1 * k1), math.floor(h1 * k1)),
                  img1_pos=(0, math.ceil(H / 2 - math.floor(h1 * k1) / 2)),
                  img2_size=(math.floor(w2 * k2), math.floor(h2 * k2)),
                  img2_pos=(math.ceil(w1 * k1), 0),
                  desc_pos=(math.floor((k1 * w1 / 2)), math.floor(H / 2 + h1 * k1 / 2)))
