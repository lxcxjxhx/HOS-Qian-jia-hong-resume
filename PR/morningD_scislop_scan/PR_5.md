# chore: add CI, flag degraded probe signals, fix small drift

**PR 链接**: [morningD/scislop-scan#5](https://github.com/morningD/scislop-scan/pull/5)
**状态**: Merged
**合并时间**: 2026-12-09T09:05:45Z
**创建时间**: 2026-12-09T08:37:16Z
**作者**: [lxcxjxhx](https://github.com/lxcxjxhx)

## 统计信息

- **新增行数**: 58
- **删除行数**: 4
- **变更文件数**: 4
- **提交数**: 1

## 变更文件

| 文件 | 状态 | 新增 | 删除 |
|------|------|------|------|
| `.github/workflows/ci.yml` | NEW | +38 | -0 |
| `.gitignore` | MOD | +3 | -0 |
| `scripts/scan.py` | MOD | +8 | -3 |
| `scripts/slop-probe.py` | MOD | +9 | -1 |

## PR 描述

机械性清理，不改变评分口径与报告版式（新增的降级提示只在信号缺失时出现）。拆成一组小改动，方便逐条否掉。

| # | 改动 | 依据 |
|---|---|---|
| 1 | 新增 CI：`py_compile` 全部脚本 + 三个入口 `--help` 冒烟 + `tests/` 存在时跑 unittest | 仓库此前没有任何 CI，最近几个 PR 带进来的 `tests/` 不会被执行，很快腐坏 |
| 2 | `probe_partial`：记录本次探测没取到的信号（`fonts` / `bitmaps` / `text`） | 缺 poppler 时 `pdffonts`/`pdfimages` 失败，`fonts=[]`、`bitmap_count=0`，**跨稿字体子集同源信号与图件计数会静默失效**，报告却照常给"未见图表异常" |
| 3 | Security Gate 行显示「探测降级：未取到 fonts, bitmaps 信号」 | 同上，让降级可见 |
| 4 | `--workers` 帮助文本 默认 3 → 2 | `scan.py:703` 是 `default=2`，README:218 也写 2 |
| 5 | 删除 `score_paper()` 未使用的 `probe_level` 参数 | 函数体内从未读取，唯一传值点在调用处 |
| 6 | `slop-probe.py --summary` 用 `os.path.basename()` | Windows 路径会打印整条 `C:\...\paper.pdf`；`citation-audit.py:720` 本来就是 basename |
| 7 | `.gitignore` 放行 `tests/**/*.json`、`references/*.json` | 全局 `*.json` 会静默吞掉任何新增夹具，只例外了一个 `tortured_phrases.json` |

## 验证

```bash
$ python3 -m py_compile scripts/*.py                       # 通过
$ python3 scripts/slop-probe.py --help && \
  python3 scripts/scan.py --help && \
  python3 scripts/citation-audit.py --help                 # 三个入口 exit 0

$ python3 scripts/slop-probe.py 'C:\path\to\good.pdf' --summary | head -1
[ALERT] good.pdf | words=98 ...                            # 修前是 'C:\path\to\good.pdf'

# 模拟半套 poppler（pdfinfo/pdftotext 在，pdffonts/pdfimages 缺失）
probe_partial = ['fonts', 'bitmaps'] | fonts = [] | bitmaps = 0
# 修前同样输入：无任何提示，报告按 fonts=[] / bitmaps=0 继续判分

# 全套 poppler 缺失时走 PyMuPDF 兜底
fitz fallback? True | probe_partial = []

$ python3 scripts/scan.py bare.pdf --no-cite --json | ...
json ok | dims 5 gate PASS partial []
```

## 范围

- 不触碰任何阈值、权重、报告结构；`tests/` 里没有新增测试文件（这组改动是纯接线，避免留下"看起来被测过"的假保证）。
- CI 里 `unittest discover` 带 `tests/` 存在判断，因此本 PR 单独合并时不会因目录缺失报错，等带测试的 PR 合入后自动生效。


## 相关链接

- **源仓库**: [morningD/scislop-scan](https://github.com/morningD/scislop-scan)
- **PR 链接**: https://github.com/morningD/scislop-scan/pull/5
- **Diff**: https://github.com/morningD/scislop-scan/pull/5.diff

---
*Auto-generated at 2026-12-09 09:34:19 UTC*
