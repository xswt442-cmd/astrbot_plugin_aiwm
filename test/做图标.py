"""生成根目录的 logo.png。

用 Pillow 将 1024×1024 定稿缩放为 256×256 RGB 图标。
生成图标前在开发环境安装 Pillow。

    python test/做图标.py
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCE_PATH = REPO_ROOT / "logo" / "artwork" / "aiwm-logo-1024.png"
OUTPUT_PATH = REPO_ROOT / "logo.png"

SIZE = 256


def main() -> None:
    source = Image.open(SOURCE_PATH).convert("RGB")
    width, height = source.size
    if (width, height) != (1024, 1024):
        sys.exit(f"源图 {width}×{height} 不是 1024×1024 定稿")

    image = source.resize((SIZE, SIZE), Image.LANCZOS)
    image.save(OUTPUT_PATH, format="PNG", optimize=True)
    print(f"{OUTPUT_PATH.relative_to(REPO_ROOT)}：{image.size[0]}×{image.size[1]} {image.mode}")
    print(f"{OUTPUT_PATH.stat().st_size} 字节")


if __name__ == "__main__":
    main()
