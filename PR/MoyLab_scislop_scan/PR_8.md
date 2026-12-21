# feat(probe): 识别纯矢量图件，避免零位图误扣（TikZ/PGFPlots/matplotlib）

**PR 链接**: [MoyLab/scislop-scan#8](https://github.com/MoyLab/scislop-scan/pull/8)
**状态**: Merged
**合并时间**: 2026-12-18T14:55:43Z
**创建时间**: 2026-12-18T07:53:03Z
**作者**: [lxcxjxhx](https://github.com/lxcxjxhx)

## 统计信息

- **新增行数**: 607
- **删除行数**: 28
- **变更文件数**: 14
- **提交数**: 1

## 变更文件

| 文件 | 状态 | 新增 | 删除 |
|------|------|------|------|
| `README.md` | MOD | +2 | -1 |
| `README_EN.md` | MOD | +2 | -1 |
| `SKILL.md` | MOD | +1 | -1 |
| `docs/developer-guide.md` | MOD | +2 | -2 |
| `docs/guide-and-faq.md` | MOD | +1 | -1 |
| `references/indicator-guide.md` | MOD | +4 | -3 |
| `references/report-template.md` | MOD | +1 | -1 |
| `references/scoring-rubric.md` | MOD | +3 | -3 |
| `scripts/scan.py` | MOD | +17 | -12 |
| `scripts/slop-probe.py` | MOD | +41 | -3 |
| `scripts/vector_figures.py` | NEW | +322 | -0 |
| `tests/test_scan_scoring.py` | MOD | +27 | -0 |
| `tests/test_slop_probe.py` | MOD | +12 | -0 |
| `tests/test_vector_figures.py` | NEW | +172 | -0 |

## PR 描述

## 问题

`pdfimages` / `page.get_images()` 只统计位图；TikZ / PGFPlots / matplotlib 矢量导出图不含位图，`bitmap_count == 0` 时实证稿会被误扣 10 分（「实验与图件完备度」20 → 10）。

实测 arXiv:1512.03385（ResNet，7 张图全部是矢量图）：修复前 `d1=10/20`、总分 **81**；修复后 `d1=20/20`、总分 **94**。

## 方案

- 新增 `scripts/vector_figures.py`（仅依赖可选 PyMuPDF）：
  - 取每页 `page.get_cdrawings()`，过滤整页背景 path，40pt 网格并查集聚成图簇；
  - 图簇与页面题注块（`Figure/Table/Algorithm + 数字 + 分隔符`）按水平重叠 + 垂直距离 ≤180pt 匹配；同一题注下的坐标轴/曲线/子图细簇**先整组合并再判退化**；Table/Algorithm 题注下的表格线、算法框排除；
  - 附近无题注时走几何回退：曲线 ≥2 或斜线段 ≥4、元素 ≥5、至少 2 条 path、包围盒不过小，且吸收进邻近已有题注图簇（多子图分簇不重复计数）；
  - 输出 `count` / `pages`（页号、题注标签、包围盒），可解释；CLI `python scripts/vector_figures.py paper.pdf --debug` 看 accept/skip 明细。
- `scripts/slop-probe.py`：poppler 与 PyMuPDF 回退两条路径都输出 `vector_figure_count` / `vector_figures`；无 PyMuPDF 时 `available=false, count=0`（等价旧行为）；`quick_flags` 把 `max(distinct_figures, vector_figure_count)` 当图件数，矢量图存在时不再触发 `zero_bitmaps_and_few_figures` / `few_figures` 误报；`--summary` 增列 `vector_figs`。
- `scripts/scan.py`：`eff_figs = max(distinct_figures, vector_figure_count)`；`vector_figs > 0` 时免除零位图 −10 及相关的「摘要数字但缺图」判定；`metrics` 增加 `vector_figs=...`，`evidence` 写明「已识别 N 张纯矢量图（bitmaps=…），按图件资产计」。
- 文档同步：`references/indicator-guide.md`、`references/scoring-rubric.md`、`references/report-template.md`、`SKILL.md`、`docs/guide-and-faq.md`、`docs/developer-guide.md`、`README.md` / `README_EN.md` 目录树与评分表。

## 怎么核实

1. **自动测试**

```bash
python -m unittest tests.test_vector_figures tests.test_scan_scoring tests.test_slop_probe -v
python -m unittest discover -s tests
```

- 新增 `tests/test_vector_figures.py`（8 个 fixture，缺 PyMuPDF 时自动 skip）：折线图+题注 → 1；柱状图（网格+柱子，仅题注可辨）→ 1；表格网格 → 0；页眉页脚横线 + 圆角框 → 0；框图 + 箭头 → 1；无题注曲线几何回退 → 1；正文句子 `Figure 1 shows ...` 不当作题注 → 0；坏 PDF 返回 `available=false` 不抛异常。
- 新增评分 / flag 回归：`vector_figure_count=3, bitmaps=0` 时 `d1=20`、无 `zero_bitmaps_and_few_figures` / `few_figures`；无矢量图时仍照旧扣 10 分。

2. **真实论文 A/B（`--no-cite`，同一环境）**

| 论文 | vector_figs（页 / 题注） | 修复前 → 后 |
| :--- | :--- | :--- |
| arXiv:1512.03385 ResNet | 7（p1–6,8；Fig 1–7） | d1 10→20，总分 **81→94** |
| arXiv:1409.0473 | 3（Fig 1–3） | 94 不变（原有位图不误伤） |
| arXiv:1706.03762 | 3（Fig 3–5 注意力可视化） | 94 不变 |
| arXiv:2001.08361 Scaling Laws | 21（Fig 1,2,4,5,7–12,14–24 等） | 1.37s；纯矢量图密集稿被正确计入 |
| arXiv:2001.04451 Reformer | 0（图件全为位图） | 不误增 |

## 已知边界

- 识别依赖页面文字题注；跨栏图/无 `Figure N` 文字题注/题注为扫描图片时可能漏检（退回旧逻辑，不会更差）；题注紧邻的装饰性矢量框偶有多计 1 的可能。
- 仅用 PyMuPDF；poppler 环境未装 PyMuPDF 时退化为原逻辑。性能：多数论文 <0.5s；LoRA（arXiv:2106.09685）约 4.7s，因为单页有 4.6 万条 drawing path。
- 只改「图件资产」计数与零位图扣分，不改语义判断；`eff_figs` 仍优先保留题注数，避免子图簇高估。


## 相关链接

- **源仓库**: [MoyLab/scislop-scan](https://github.com/MoyLab/scislop-scan)
- **PR 链接**: https://github.com/MoyLab/scislop-scan/pull/8
- **Diff**: https://github.com/MoyLab/scislop-scan/pull/8.diff

---
*Auto-generated at 2026-12-21 03:51:47 UTC*
