# fix(citations): stop scoring rate-limit/timeout failures as fake references

**PR 链接**: [morningD/scislop-scan#4](https://github.com/morningD/scislop-scan/pull/4)
**状态**: Merged
**合并时间**: 2026-12-09T09:05:38Z
**创建时间**: 2026-12-09T07:39:34Z
**作者**: [lxcxjxhx](https://github.com/lxcxjxhx)

## 统计信息

- **新增行数**: 155
- **删除行数**: 6
- **变更文件数**: 3
- **提交数**: 1

## 变更文件

| 文件 | 状态 | 新增 | 删除 |
|------|------|------|------|
| `scripts/citation-audit.py` | MOD | +30 | -4 |
| `scripts/scan.py` | MOD | +13 | -2 |
| `tests/test_citation_audit.py` | NEW | +112 | -0 |

## PR 描述

Closes #3. 需要 review 后我再动手改的是评分口径（见文末「未覆盖」）。

## 问题

`verify_one()` 把「查无此文」和「这次没查成」合并成同一个 `UNVERIFIED`（`citation-audit.py:487` 的 `if not meta:`），而 `scan.py:281-288` 对 `UNVERIFIED` 的解释是**虚构文献**：扣最多 12 分，并生成「确认是刚发表论文…还是虚构文献」的行动项。一次 429 风暴就能把一份正常稿件的文献维度从 20/20 打到 8/20（ALERT）。

## 改动

**`scripts/citation-audit.py`**

1. 新增 `_is_transient_lookup_error()`：
   - 传输层失败 → `LOOKUP_FAILED`：`err:*`、`arxiv_err:*`、`arxiv_empty`（arXiv 限流时返回 `Error` 文本）、`http_403/408/429/5xx`；
   - 确实查不到 → 仍是 `UNVERIFIED`：`http_404`、`http_410`、`not_found`、`arxiv_not_found`。
2. `verify_one()` 收集三个端点（DOI → arXiv → 标题）的全部错误，任一为传输层失败且未命中即 `LOOKUP_FAILED`；`note` 保留去重后的完整错误链（`http_429; err:timed out`），便于排查。
3. `print_summary()` 增加 `LOOKUP_FAILED=` 计数。

**`scripts/scan.py`**

4. `lf = counts["LOOKUP_FAILED"]`；`eff_audited = audited - non_p - lf`，即核验未完成的条目既不进分母、也不按 UNV 罚分。
5. 有 `lf` 时写入 evidence（`N 条因网络/限流未完成核验(未计入未验证)`）；`lf` 占一半以上时给重跑建议（降 `--workers` / 提超时 / 先 `--no-cite`）。
6. 覆盖率不足一半时，即使分数 ≥16 该维度也不得判 `PASS`（降为 `WATCH`）——避免「大部分没查成」被读成「全部通过」。

**`tests/test_citation_audit.py`**（新增，纯标准库、不联网、不需要 PDF）

## 验证

**单元测试**

```
$ python3 -m unittest discover -s tests -v
test_transport_failures_are_transient ... ok
test_genuine_not_found_is_not_transient ... ok
test_verify_one_marks_ratelimit_as_lookup_failed ... ok
test_lookup_failed_is_not_punished ... ok
test_lookup_failed_does_not_dilute_unverified_penalty ... ok
test_partial_failure_cannot_be_pass ... ok
Ran 6 tests in 0.091s
OK
```

把两个脚本回退到 `main` 再跑：`FAILED (failures=4, errors=2)`。

**状态映射（monkeypatch 传输层）**

```
transport=http_429       -> status=LOOKUP_FAILED  note=http_429
transport=http_503       -> status=LOOKUP_FAILED  note=http_503
transport=err:timed out  -> status=LOOKUP_FAILED  note=err:timed out
transport=http_404       -> status=UNVERIFIED     note=http_404
```

**评分（audited=20）**：`VERIFIED=15 + LOOKUP_FAILED=5` 现在与 `VERIFIED=20` 同分（d3 20/20），evidence 里写明 5 条未完成；`VERIFIED=14 + UNV=5 + LF=1` 的分母是 19，UNV 惩罚不被稀释。

**活网络冒烟**（防止 `note` 拼接改动引入异常）：

```
$ python3 scripts/citation-audit.py refs.txt --text-only --summary --max-refs 1
[CITATION AUDIT] refs.txt | parsed=1 audited=1 time=26.09s | VERIFIED=0 LOW_CONF=1
YEAR_MISMATCH=0 UNVERIFIED=0 RETRACTED=0 NON_PAPER=0 LOOKUP_FAILED=0
```

## 未覆盖

- **评分口径本身没动**：0 字节 PDF 仍能拿到 71/100、无图无表的纯文字稿实证维度仍 18/20（「从满分往下扣、空输入无信号」）。这类改动会影响历史报告可比性，等维护者定规则后我再提 PR。
- `scan.py:170/176/190` 引用的 `empirical_no_bitmaps` / `low_figures_no_qualitative` / `zero_variance_with_seeds` 三个 flag 名在 `quick_flags()` 里并不存在（连同上一条一起处理更合适）。
- 未改 `_http_get_json` 的重试策略本身（抖动/退避/全局限速）。只做了状态分类；即便限流照旧发生，也不再被误判为造假。


## 相关链接

- **源仓库**: [morningD/scislop-scan](https://github.com/morningD/scislop-scan)
- **PR 链接**: https://github.com/morningD/scislop-scan/pull/4
- **Diff**: https://github.com/morningD/scislop-scan/pull/4.diff

---
*Auto-generated at 2026-12-09 09:34:19 UTC*
