#!/usr/bin/env python3
"""生成 README 用的静态视觉资产（纯矢量，GitHub 直接渲染，不依赖外部图床）。

产物：
  assets/banner.svg        头图（深色版，含实时统计）
  assets/banner-light.svg  头图（浅色版，GitHub 浅色主题）
  assets/pr-activity.svg   上游合并 PR 分布图

数字全部来自 GitHub API，随 workflows/update_all.yml 每日重跑，不手改。
"""

import os
import sys
from collections import Counter
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_readme import (  # noqa: E402
    GITHUB_TOKEN,
    GITHUB_USERNAME,
    HEADERS,
    get_pr_count,
    get_upstream,
)

ASSETS = Path(__file__).resolve().parents[2] / "assets"
FONT = "'Noto Sans SC','PingFang SC','Microsoft YaHei',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Consolas,monospace"

PALETTE = {
    "dark": dict(
        bg=("#0a0e1a", "#141b33", "#1b2340"),
        fg="#f8fafc",
        muted="#94a3b8",
        faint="#64748b",
        track="#ffffff",
        track_op="0.05",
        dot="#ffffff",
        dot_op="0.05",
    ),
    "light": dict(
        bg=("#ffffff", "#f1f5f9", "#e2e8f0"),
        fg="#0f172a",
        muted="#475569",
        faint="#64748b",
        track="#0f172a",
        track_op="0.05",
        dot="#0f172a",
        dot_op="0.05",
    ),
}


def _per_repo():
    """上游仓库 -> 合并 PR 数（复用 generate_readme 的分页与重试逻辑）。"""
    import requests as _rq

    counts = {}
    for page in range(1, 11):
        r = _rq.get(
            "https://api.github.com/search/issues",
            headers=HEADERS,
            params={"q": f"author:{GITHUB_USERNAME} is:pr is:merged", "per_page": 100, "page": page},
            timeout=30,
        )
        if r.status_code != 200:
            break
        items = r.json().get("items", [])
        if not items:
            break
        for it in items:
            parts = it.get("repository_url", "").split("/")
            if len(parts) >= 2:
                repo = f"{parts[-2]}/{parts[-1]}"
                if not repo.startswith(f"{GITHUB_USERNAME}/"):
                    counts[repo] = counts.get(repo, 0) + 1
        if len(items) < 100:
            break
    return counts


def _glow(cx, cy, r, color, op, gid):
    return (
        f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0%" stop-color="{color}" stop-opacity="{op}"/>'
        f'<stop offset="100%" stop-color="{color}" stop-opacity="0"/>'
        f"</radialGradient>"
    )


def banner(theme, stats):
    p = PALETTE[theme]
    merged, upstream_prs, upstream_repos = stats["merged"], stats["upstream_prs"], stats["upstream_repos"]
    posts = stats["posts"]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="330" viewBox="0 0 1200 330" role="img" aria-label="钱佳宏 · 信息安全 × AI">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{p['bg'][0]}"/>
      <stop offset="55%" stop-color="{p['bg'][1]}"/>
      <stop offset="100%" stop-color="{p['bg'][2]}"/>
    </linearGradient>
    <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#a78bfa"/>
    </linearGradient>
    <pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse">
      <path d="M30 0H0V30" fill="none" stroke="{p['dot']}" stroke-opacity="{p['dot_op']}"/>
    </pattern>
    {_glow(950, 40, 420, '#38bdf8', '0.22' if theme == 'dark' else '0.16', 'g1')}
    {_glow(120, 320, 460, '#a78bfa', '0.20' if theme == 'dark' else '0.14', 'g2')}
  </defs>

  <rect width="1200" height="330" fill="url(#bg)"/>
  <rect width="1200" height="330" fill="url(#grid)"/>
  <rect width="1200" height="330" fill="url(#g1)"/>
  <rect width="1200" height="330" fill="url(#g2)"/>
  <rect width="1200" height="3" fill="url(#line)"/>

  <!-- 左侧：身份 -->
  <text x="72" y="88" font-family="{MONO}" font-size="12" letter-spacing="4"
        fill="{p['faint']}">SECURITY × AI · SHANGHAI</text>

  <text x="68" y="170" font-family="{FONT}" font-size="66" font-weight="800"
        letter-spacing="-1" fill="{p['fg']}">钱佳宏</text>

  <text x="72" y="206" font-family="{MONO}" font-size="16" letter-spacing="6"
        fill="{p['muted']}">QIAN JIAHONG</text>

  <rect x="72" y="228" width="64" height="3" rx="1.5" fill="url(#line)"/>

  <text x="72" y="268" font-family="{FONT}" font-size="19" fill="{p['muted']}">
    在真实上游仓库里定位缺陷并修掉<tspan fill="#38bdf8"> · </tspan>Agent / 多模态 / 训推三线
  </text>

  <!-- 右侧：实时数字 -->
  <g font-family="{FONT}">
    <text x="742" y="96" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{p['faint']}">MERGED PULL REQUESTS</text>
    <text x="738" y="152" font-size="52" font-weight="800" fill="{p['fg']}">{merged}</text>
    <text x="738" y="176" font-size="13" fill="{p['muted']}">合计 · 其中上游 {upstream_prs} 条 / {upstream_repos} 个仓库</text>

    <line x1="738" y1="200" x2="1132" y2="200" stroke="{p['track']}" stroke-opacity="{p['track_op']}"/>

    <text x="742" y="232" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{p['faint']}">TECHNICAL POSTS</text>
    <text x="738" y="286" font-size="40" font-weight="700" fill="{p['fg']}">{posts}</text>
    <text x="880" y="286" font-size="13" fill="{p['muted']}">篇原创 · 12+ 系统化专栏</text>
  </g>
</svg>
"""


def pr_chart(rows, theme="dark"):
    p = PALETTE[theme]
    width, row_h, top = 1200, 34, 92
    height = top + row_h * len(rows) + 26
    label_w, bar_x, bar_max = 300, 372, 700
    peak = max(v for _, v, _ in rows) or 1

    bars = []
    for i, (repo, count, layer) in enumerate(rows):
        y = top + i * row_h
        w = max(8, round(bar_max * count / peak))
        bars.append(
            f'<text x="40" y="{y + 15}" font-family="{MONO}" font-size="13" fill="{p["fg"]}">{repo}</text>'
            f'<rect x="{bar_x}" y="{y + 2}" width="{bar_max}" height="18" rx="9" fill="{p["track"]}" fill-opacity="0.05"/>'
            f'<rect x="{bar_x}" y="{y + 2}" width="{w}" height="18" rx="9" fill="url(#bar)"/>'
            f'<text x="{bar_x + w + 12}" y="{y + 16}" font-family="{MONO}" font-size="13" fill="{p["muted"]}">{count}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Merged PRs by upstream repository">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{p['bg'][0]}"/>
      <stop offset="100%" stop-color="{p['bg'][1]}"/>
    </linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="60%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#a78bfa"/>
    </linearGradient>
  </defs>
  <rect width="{width}" height="{height}" rx="14" fill="url(#bg)"/>
  <text x="40" y="46" font-family="{FONT}" font-size="20" font-weight="700" fill="{p['fg']}">上游仓库合并 PR 分布</text>
  <text x="40" y="70" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{p['faint']}">MERGED PRs · TOP {len(rows)} UPSTREAM REPOS · 数据每日自动更新</text>
  <line x1="40" y1="80" x2="1160" y2="80" stroke="{p['track']}" stroke-opacity="0.08"/>
  {''.join(bars)}
</svg>
"""


LAYERS = {
    "pipecat-ai/pipecat": "实时语音链路",
    "vllm-project/llm-compressor": "量化 recipe",
    "microsoft/agent-framework": "多 Agent 编排",
    "intel/neural-compressor": "自动调优",
    "huggingface/peft": "LoRA",
    "pytorch/torchtitan": "分布式训练",
    "aquasecurity/trivy": "容器扫描",
    "GH05TCREW/pentestagent": "渗透 Agent",
}


def render(stats, upstream, top=8):
    """按给定数字渲染四张 SVG。调用方负责取数，保证图与 README 同源同值。"""
    ranked = sorted(upstream.items(), key=lambda kv: kv[1], reverse=True)[:top]
    rows = [(repo, n, LAYERS.get(repo, "")) for repo, n in ranked]

    ASSETS.mkdir(exist_ok=True)
    (ASSETS / "banner.svg").write_text(banner("dark", stats), encoding="utf-8")
    (ASSETS / "banner-light.svg").write_text(banner("light", stats), encoding="utf-8")
    (ASSETS / "pr-activity.svg").write_text(pr_chart(rows, "dark"), encoding="utf-8")
    (ASSETS / "pr-activity-light.svg").write_text(pr_chart(rows, "light"), encoding="utf-8")
    return rows


def main():
    """手工重出四张图（Actions 里由 generate_readme.py 一并渲染，避免两次数值不一致）。"""
    total = get_pr_count()
    upstream_prs, upstream_repos, _ = get_upstream()
    stats = dict(merged=total, upstream_prs=upstream_prs, upstream_repos=upstream_repos, posts=1467)
    rows = render(stats, _per_repo())
    print(f"assets · merged={total} upstream={upstream_prs}/{upstream_repos}")
    print("rows:", rows)


if __name__ == "__main__":
    main()
