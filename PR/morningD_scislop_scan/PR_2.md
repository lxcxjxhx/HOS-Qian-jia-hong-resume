# fix(probe): tolerate unparseable PDFs in batch cross-comparison

**PR 链接**: [morningD/scislop-scan#2](https://github.com/morningD/scislop-scan/pull/2)
**状态**: Merged
**合并时间**: 2026-12-09T09:05:30Z
**创建时间**: 2026-12-09T06:36:59Z
**作者**: [lxcxjxhx](https://github.com/lxcxjxhx)

## 统计信息

- **新增行数**: 58
- **删除行数**: 3
- **变更文件数**: 2
- **提交数**: 1

## 变更文件

| 文件 | 状态 | 新增 | 删除 |
|------|------|------|------|
| `scripts/slop-probe.py` | MOD | +13 | -3 |
| `tests/test_slop_probe.py` | NEW | +45 | -0 |

## PR 描述

Closes #1.

## 问题

`cross_compare()` 对所有探测结果无条件取 `r["pdfinfo"]`，而 `probe_pdf()` 对**解析失败**的 PDF 返回的是 `{"path", "errors"}`（`slop-probe.py:815`、`822-823`、`_probe_pdf_with_fitz()` 失败分支）。因此同批里只要有一篇坏稿，`scan.py` / `slop-probe.py` 都会在交叉对比阶段抛 `KeyError: 'pdfinfo'` 退出，**其余正常稿件的报告全部丢失**——README 场景 2 的整目录体检因此在组会级别的脏输入（残包、0 字节、加密/扫描件）上不可用。

```
  File "scripts/scan.py", line 722, in main
    cc = probe_mod.cross_compare(raw_probes) if len(raw_probes) >= 2 else None
  File "scripts/slop-probe.py", line 993, in cross_compare
    x = {"producer_identical": len({r["pdfinfo"].get("Producer", "") for r in results}) == 1}
KeyError: 'pdfinfo'
```

## 改动（`scripts/slop-probe.py`）

1. **`cross_compare()`**：先筛出带 `pdfinfo` 的可解析结果再比对；少于 2 篇可比较时返回 `None`（此时单边"同源"结论没有意义，空集还会让 `producer_identical` 假阳性为 `true`）。`creation_date_sorted` / `font_subset_overlap` 一并改用筛选后的集合。
2. **`classify_level()`**：解析失败直接判 `ALERT`。修前 `slop-probe.py --summary` 会把 0 字节文件印成 `[CLEAN] | words=0 figs=0 ...`，与 `scan.py:518` 的 `if probe_res.get("errors"): risk_level = "ALERT"` 自相矛盾。
3. **`print_summary()`**：把 `p["errors"]` 打在 flags 下方，让 ALERT 有据可查。

## 验证

**Before**（`main`@`57a2f0e`）：

```
$ python3 scripts/scan.py good.pdf bad.pdf --no-cite
KeyError: 'pdfinfo'            # exit 1，无任何报告输出
$ python3 scripts/slop-probe.py good.pdf bad.pdf --summary
[ALERT] good.pdf | ...
[CLEAN] bad.pdf  | words=0 figs=0 bitmaps=- ...     # 坏稿被判 CLEAN
```

**After**：

```
$ python3 scripts/scan.py good.pdf bad.pdf --no-cite
### 1. good.pdf
**Score: 79/100 (Grade: B · ALERT)**
### 2. bad.pdf
**Score: 71/100 (Grade: C · ALERT)**
> | 实验与图件完备度 | 0/20 | ... | PDF 解析失败: PyMuPDF open failed: ... |

$ python3 scripts/slop-probe.py good.pdf bad.pdf --summary
[ALERT] good.pdf | ...
[ALERT] bad.pdf | words=0 figs=0 ...
        [ERROR] ["PyMuPDF open failed: Failed to open file 'bad.pdf' as type pdf."]
```

**目录批量**（`good.pdf` + 其副本 + 0 字节 + 损坏 PDF，共 4 篇）：`scan.py <dir> --no-cite` 退出码 0，4 篇均有报告，`cross_paper` 用两份可解析稿正常输出；只剩 1 篇可解析时 `cross_paper` 为 `None`、报告不再渲染跨稿表（`--json` 同样验证）。

**回归测试**（新增 `tests/test_slop_probe.py`，仅标准库，无需 PDF 样本与网络）：

```
$ python3 -m unittest discover -s tests -v
test_classify_level_alerts_on_parse_error ... ok
test_cross_compare_needs_two_parseable ... ok
test_cross_compare_skips_unparseable ... ok
Ran 3 tests in 0.029s
OK
```

把 `scripts/slop-probe.py` 回退到 `main` 再跑同一批测试：`FAILED (failures=1, errors=2)`，即三条确实覆盖了本缺陷。

## 范围

- 只改 `cross_compare` / `classify_level` / `print_summary` 三处 + 一个测试文件，不动评分规则、阈值与报告版式。
- 已知**未处理**、已在 #1 里单列的两点：解析失败稿件仍会拿到 71/100（结构维度 15/15 吃了空指标）、`scan.py:12` 的 `--workers` 默认值文档漂移。这两项涉及评分口径与文档，留给维护者定，可另开 PR。


## 相关链接

- **源仓库**: [morningD/scislop-scan](https://github.com/morningD/scislop-scan)
- **PR 链接**: https://github.com/morningD/scislop-scan/pull/2
- **Diff**: https://github.com/morningD/scislop-scan/pull/2.diff

---
*Auto-generated at 2026-12-09 10:13:47 UTC*
