"""校验三个方向版简历：资源引用可解析、PDF 存在且为一页。

用法：python directions/check.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
DIRS = ["agent-security", "embodied-ai", "ai-infra"]


def check(direction: str) -> list[str]:
    d = ROOT / direction
    html, pdf = d / "resume.html", d / "resume.pdf"
    errors = []
    if not html.exists():
        return [f"{direction}: 缺 resume.html"]
    text = html.read_text(encoding="utf-8")
    for ref in re.findall(r'(?:href|src)="(\.\./[^"]+)"', text):
        if not (d / ref).resolve().exists():
            errors.append(f"{direction}: 引用不存在 {ref}")
    if "resume.css" not in text:
        errors.append(f"{direction}: 未挂共用样式")
    if not pdf.exists():
        errors.append(f"{direction}: 缺 resume.pdf（按 directions/README.md 重新打印）")
        return errors
    pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf.read_bytes()))
    if pages != 1:
        errors.append(f"{direction}: PDF 为 {pages} 页，超过一页")
    return errors


def main() -> int:
    errs = [e for d in DIRS for e in check(d)]
    print("\n".join(errs) if errs else f"OK: {', '.join(DIRS)} 均可解析资源且为 1 页")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
