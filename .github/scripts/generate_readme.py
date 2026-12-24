#!/usr/bin/env python3
"""
自动生成 README.md 的脚本
从各个数据源获取最新信息并更新 README
"""

import requests
import base64
from datetime import datetime
import os
import re
import time

# 配置
GITHUB_TOKEN = os.environ.get('GITHUB_TOKEN')
GITHUB_USERNAME = 'lxcxjxhx'
HEADERS = {'Authorization': f'token {GITHUB_TOKEN}'} if GITHUB_TOKEN else {}


# 「第三方上游核心代码 PR」口径（唯一对外数字）：
#   - 只在第三方仓库（非 lxcxjxhx/*）里、已合并的 PR；
#   - 只算改动可观察运行行为的代码（fix / feat / perf / 行为修复型 refactor）；
#   - 文档、docstring、注释、拼写、anchor、i18n、typing 注解、纯格式化、
#     CI 配置、测试、依赖升级一律不计。
NON_CORE_TITLE = re.compile(
    r'\bdocs?\b|\bdocstrings?\b|documentation|\btypo\b|\banchor\b|\bi18n\b|\btyping\b|annotation|'
    r'\bunused\b|flake8|\bREADME\b|CHANGELOG|comment|Returns section|Args block',
    re.I,
)
NON_CORE_PATH = re.compile(
    r'(^|/)(docs?|tests?|\.github)/|\.(md|rst|txt|pyi|po|lock)$|'
    r'(^|/)test_[^/]*$|(^|/)package-lock\.json$',
    re.I,
)


def is_core_change(title, filenames):
    """标题与改动文件都过了核心口径才算一条核心代码 PR。"""
    if NON_CORE_TITLE.search(title or ''):
        return False
    return any(not NON_CORE_PATH.search(f or '') for f in (filenames or []))


_FILES_CACHE = {}


def _pr_files(repo, number):
    """PR 改动文件列表（缓存 + 重试）；失败返回 None，按「不计」处理。"""
    key = (repo, number)
    if key in _FILES_CACHE:
        return _FILES_CACHE[key]
    url = f'https://api.github.com/repos/{repo}/pulls/{number}/files?per_page=100'
    files = None
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                files = [f.get('filename', '') for f in r.json()]
                break
            print(f'  pr files {repo}#{number}: HTTP {r.status_code}')
        except requests.RequestException as e:
            print(f'  pr files {repo}#{number}: {type(e).__name__}')
        time.sleep(2 * (attempt + 1))
    _FILES_CACHE[key] = files
    return files


def is_core_pr(repo, number, title):
    # 标题先筛：docs/docstring/i18n 类直接跳过，省掉 files API 调用
    if NON_CORE_TITLE.search(title or ''):
        return False
    files = _pr_files(repo, number)
    if files is None:
        return False
    return is_core_change(title, files)


def _merged_search_page(page, retries=3):
    """单页搜索，带重试；失败返回 None（GitHub 偶发 SSL EOF / secondary rate limit）。"""
    url = (
        f'https://api.github.com/search/issues?q=author:{GITHUB_USERNAME}+is:pr+is:merged'
        f'&per_page=100&page={page}'
    )
    for attempt in range(retries):
        try:
            r = requests.get(url, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                return r.json()
            print(f'  search page {page}: HTTP {r.status_code}')
        except requests.RequestException as e:
            print(f'  search page {page}: {type(e).__name__}')
        time.sleep(2 * (attempt + 1))
    return None


def get_upstream(limit_pages=10, keep_items=False):
    """兼容旧调用：返回 (核心代码 PR 数, 仓库数, 核心条目列表)。"""
    prs, repos, kept, _dist = _get_upstream_full(limit_pages)
    return prs, repos, (kept if keep_items else [])


def _get_upstream_full(limit_pages=10):
    """第三方上游核心代码 PR 统计：(核心 PR 数, 仓库数, 最近核心条目, {repo: 数})。

    README 正文、SVG 与 PR/README.md 都走同一个 `is_core_change` 口径，
    避免出现第二套数字。
    """
    if not GITHUB_TOKEN:
        return None, None, [], {}

    counts = {}
    kept = []
    for page in range(1, limit_pages + 1):
        data = _merged_search_page(page)
        if data is None:
            return None, None, [], {}
        items = data.get('items', [])
        if not items:
            break
        for it in items:
            parts = it.get('repository_url', '').split('/')
            if len(parts) < 2:
                continue
            repo = f'{parts[-2]}/{parts[-1]}'
            if repo.startswith(f'{GITHUB_USERNAME}/'):
                continue
            title = (it.get('title') or '').strip()
            if not is_core_pr(repo, it.get('number'), title):
                continue
            counts[repo] = counts.get(repo, 0) + 1
            kept.append({
                'repo': repo,
                'number': it.get('number'),
                'title': title,
                'date': (it.get('closed_at') or '')[:10],
            })
        if len(items) < 100:
            break

    kept.sort(key=lambda x: x['date'], reverse=True)
    return sum(counts.values()), len(counts), kept, counts


def get_upstream_counts(limit_pages=10):
    """兼容旧调用：只要 (PR 数, 仓库数)。"""
    prs, repos, _ = get_upstream(limit_pages)
    return prs, repos


def _previous_upstream_counts():
    """接口失败时沿用上一次 README 里的数字，宁可旧也不写 0。"""
    try:
        text = open('README.md', encoding='utf-8').read()
    except OSError:
        return None, None
    m = re.search(r'\*\*(\d+)\*\* 条第三方上游核心代码已合并 PR · \*\*(\d+)\*\* 个仓库', text)
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def generate_readme():
    """生成 README 内容"""
    upstream_prs, upstream_repos, recent, upstream_dist = _get_upstream_full()
    if upstream_prs is None:
        upstream_prs, upstream_repos = _previous_upstream_counts()
        print('  upstream counts unavailable, reusing previous README values')
        recent = []
    upstream_prs = upstream_prs or 0
    upstream_repos = upstream_repos or 0
    # 每个仓库最多 1 条，避免「最近合并」被单一仓库刷屏
    seen_repos = set()
    recent_picked = []
    for it in recent:
        if it['repo'] in seen_repos:
            continue
        seen_repos.add(it['repo'])
        recent_picked.append(it)
        if len(recent_picked) == 6:
            break
    recent = recent_picked
    recent_lines = [
        "| [{repo}](https://github.com/{repo}) | [#{num}](https://github.com/{repo}/pull/{num}) | {title} | {date} |".format(
            repo=it['repo'],
            num=it['number'],
            title=it['title'].replace('|', '\\|')[:88],
            date=it['date'][5:].replace('-', '/'),
        )
        for it in recent
    ]
    recent_md = '\n'.join(recent_lines) or '| — | — | 数据源暂不可用，下次自动更新 | — |'
    
    current_date = datetime.now().strftime('%B %Y')
    
    readme = f"""
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner.svg">
    <img src="./assets/banner-light.svg" alt="钱佳宏 · 信息安全 × AI" width="100%">
  </picture>
</p>

<p align="center">
  <a href="#s-now"><kbd>现在</kbd></a>
  <a href="#s-tracks"><kbd>三个方向</kbd></a>
  <a href="#s-proof"><kbd>代表性修复</kbd></a>
  <a href="#s-recent"><kbd>最近合并</kbd></a>
  <a href="#s-resume"><kbd>简历</kbd></a>
  <a href="#s-projects"><kbd>项目</kbd></a>
  <a href="#s-stack"><kbd>技术栈</kbd></a>
  <a href="#s-contact"><kbd>联系</kbd></a>
  &nbsp;│&nbsp;
  <a href="README.en.md">English</a>
</p>

<a id="s-now"></a>

## 🧭 现在

**钱佳宏 / Qian Jiahong** · 上海 · 本科 · 随时到岗

信息安全起手，这两年把重心压在 AI 系统的工程侧：**在真实上游仓库里定位缺陷并提交修复**，而不是只在自己项目里跑通。下面每条都带可点开的 PR 链接——能不能改、改到了哪一层，点进去就能核对。

> **{upstream_prs}** 条第三方上游核心代码已合并 PR · **{upstream_repos}** 个仓库 · 每条可点开（[口径与全量清单](./PR/README.md)；仅计改变运行行为的代码，不含文档、docstring、i18n、CI 与自有仓库）

<a id="s-tracks"></a>

## 🧩 三个方向

同一套能力拆成三条投递线，每份都是**一页纸**：事实口径一致，叙事重心不同。

| 方向 | 一句话定位 | 主打证据 | PDF |
| --- | --- | --- | :---: |
| 🛡️ **Agent Security** | 会写扫描器、也懂 Agent 运行时边界的安全工程师 | pentestagent · strix · trivy · zaproxy · bearer · DefectDojo · SkillEvaluator | [PDF](./directions/agent-security/resume.pdf) |
| 🤖 **Embodied AI** | 能把 ASR→LLM→TTS 实时链路跑通并改上游的人 | pipecat · agent-framework · Isaac Lab · FoldMobileGym | [PDF](./directions/embodied-ai/resume.pdf) |
| ⚙️ **AI Infra** | 在量化 / 算子 / 推理服务交界处定位缺陷的人 | llm-compressor · TransformerEngine · peft · neural-compressor | [PDF](./directions/ai-infra/resume.pdf) |

<a id="s-proof"></a>

## 🎯 三条能说清细节的修复

不靠「参与 / 负责」判断含金量：问题在哪、怎么定位、改完影响什么。

> **`pipecat-ai/pipecat` #6575** — MLX Whisper 流式解码会把同一段语音重复吐出来。按压缩比过滤候选分段，把语音幻觉从「偶发」变成「可判定」；同框架另有 await 语义、百分比与货币解析、UTF-8 配置读写等核心修复。

> **`NVIDIA/TransformerEngine` #3891** — 融合 `cross_entropy` 在整块输入为 `-inf` 时，分母算出 0，loss 直接变 NaN 并污染后续训练。改为保持分母有限值，使极端 batch 不再炸训练。

> **`vllm-project/llm-compressor` #3557** — GLM 系 MoE 的 router score function 写死，换 `model_type` 后量化配置错配。改为按模型类型推断打分函数，配方不再需要人工兜底。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pr-activity.svg">
    <img src="./assets/pr-activity-light.svg" alt="上游仓库合并 PR 分布" width="100%">
  </picture>
</p>

<a id="s-recent"></a>

## 🕒 最近合并

自动取最近 6 条第三方上游核心代码合并记录，也就是这周真实在改的东西。

| 仓库 | PR | 标题 | 合并 |
| --- | :---: | --- | :---: |
{recent_md}

<p align="center">
  <a href="./PR/README.md"><img src="https://img.shields.io/badge/📊_逐条_PR_记录-全部可点开-10B981?style=for-the-badge&logo=github&logoColor=white" alt="PR records"></a>
</p>

<a id="s-resume"></a>

## 📄 简历

| 版本 | 叙事重心 | 文件 |
| --- | --- | :---: |
| 通用版 | 安全 × AI 全景 | [HTML](./resume.html) · [中文 PDF](./简历%20钱佳宏.pdf) · [EN PDF](./Resume%20Qian%20Jiahong.pdf) |
| Agent Security | Agent 运行时边界、SAST+LLM 级联、漏洞管理 | [HTML](./directions/agent-security/resume.html) · [PDF](./directions/agent-security/resume.pdf) |
| Embodied AI | 实时语音链路、多 Agent 编排、Isaac Lab | [HTML](./directions/embodied-ai/resume.html) · [PDF](./directions/embodied-ai/resume.pdf) |
| AI Infra | 量化压缩、算子数值、vLLM 训推 | [HTML](./directions/ai-infra/resume.html) · [PDF](./directions/ai-infra/resume.pdf) |

<sub>目录结构、事实口径与「加一个新方向」的流程：[directions/README.md](./directions/README.md)。</sub>

<a id="s-projects"></a>

## 📌 项目

| 项目 | 在做什么 | 状态 |
| --- | --- | :---: |
| **[intel/auto-round](https://github.com/intel/auto-round)** | LLM 量化 / 推理优化工具链上游贡献：16 条合并 PR（核心 8），Triton 融合算子、量化参数与跨平台读写修复 | 上游贡献 |
| **[pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat)** | 实时语音 / 多模态 Agent 框架上游贡献：15 条合并 PR（核心 11），ASR 后处理、flow await 语义、百分比/货币解析与 UTF-8 读写 | 上游贡献 |
| **[HOS-LS](https://github.com/{GITHUB_USERNAME}/HOS-LS)** | AI 驱动的代码安全分析与攻击链推理：规则先筛 → 多 Agent 语义复核 → AST 证据固定 | 已提交公司交付平台 |
| **[HOS_SKILL_WORKFLOW](https://github.com/{GITHUB_USERNAME}/HOS_SKILL_WORKFLOW)** | HOS 工作流提示词工厂：任务编排、Prompt 资产化、可复跑模板 | 持续维护 |
| **[HOS-MATCH-PROJECT](https://github.com/{GITHUB_USERNAME}/HOS-MATCH-PROJECT)** | Intel AI 竞赛：Qwen2.5 + 知识图谱的威胁检测与可视化 | 获奖项目 |
| **[BOS-NI](https://github.com/{GITHUB_USERNAME}/BOS-NI)** | 安全运营文档知识库（绿盟实习期间沉淀） | 内部转公开 |

<a id="s-stack"></a>

## 🧰 技术栈

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/C%2FC%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white">
  <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white">
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white">
  <img src="https://img.shields.io/badge/vLLM-FFD21E?style=flat-square&logo=vllm&logoColor=black">
  <img src="https://img.shields.io/badge/PEFT%2FLoRA-6E56CF?style=flat-square">
  <img src="https://img.shields.io/badge/OpenVINO-0F62FE?style=flat-square&logo=intel&logoColor=white">
  <img src="https://img.shields.io/badge/MCP-111827?style=flat-square">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white">
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white">
  <img src="https://img.shields.io/badge/Burp_Suite-FF6633?style=flat-square&logo=burpsuite&logoColor=white">
  <img src="https://img.shields.io/badge/IDA%2Fradare2-1E293B?style=flat-square">
  <img src="https://img.shields.io/badge/Frida-000000?style=flat-square&logo=frida&logoColor=white">
  <img src="https://img.shields.io/badge/Semgrep-1B4D3E?style=flat-square">
</p>

<a id="s-contact"></a>

## 📬 联系

**上海** · [+86 199 2105 7118](tel:+8619921057118) · [aqfxz_zh@qq.com](mailto:aqfxz_zh@qq.com) · CSDN **[Security Hyacinth](https://security-hyacinth.blog.csdn.net/)** 1,467 篇原创 · 12+ 系统化专栏

<p align="center">
  <a href="https://github.com/{GITHUB_USERNAME}"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
  <a href="https://security-hyacinth.blog.csdn.net/"><img src="https://img.shields.io/badge/CSDN-FC5531?style=for-the-badge&logo=c&logoColor=white" alt="CSDN"></a>
  <a href="https://pypi.org/user/security_hyacinth/"><img src="https://img.shields.io/badge/PyPI-3775A9?style=for-the-badge&logo=pypi&logoColor=white" alt="PyPI"></a>
  <a href="https://huggingface.co/{GITHUB_USERNAME}"><img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face"></a>
  <a href="./Resume%20Qian%20Jiahong.pdf"><img src="https://img.shields.io/badge/Resume-PDF-0A84FF?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Resume"></a>
</p>

---

<p align="center">
  <sub>README / 横幅 / 图表均由 GitHub Actions 从 GitHub API 自动生成 · 最后更新 {datetime.now().strftime('%Y-%m-%d %H:%M')} UTC</sub><br>
  <img src="https://komarev.com/ghpvc/?username={GITHUB_USERNAME}&style=flat-square&color=0A84FF" alt="Profile Views">
</p>
"""
    
    stats = dict(
        core_prs=upstream_prs,
        core_repos=upstream_repos,
        posts=1467,  # CSDN 原创数，人工维护
    )
    return readme, stats, upstream_dist


if __name__ == '__main__':
    readme_content, stats, upstream_dist = generate_readme()
    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme_content)
    print("✅ README.md 已生成")

    try:
        from generate_assets import render
    except ImportError:
        print("  (跳过图渲染：generate_assets.py 不在同目录)")
    else:
        rows = render(stats, upstream_dist)
        print(f"✅ assets · core_prs={stats['core_prs']} core_repos={stats['core_repos']} · {len(rows)} bars")
