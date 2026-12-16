#!/usr/bin/env python3
"""
GitHub Actions workflow script to auto-update PR records.
Fetches merged PRs, generates per-PR detail files, and updates README files.
"""

import os
import sys
import time
import json
import requests
from datetime import datetime
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_readme import NON_CORE_TITLE, is_core_change  # noqa: E402

GITHUB_TOKEN = os.environ.get('GITHUB_TOKEN')
USERNAME = 'lxcxjxhx'
HEADERS = {'Authorization': f'token {GITHUB_TOKEN}'}


def get_merged_prs(limit_pages=10):
    """所有已合并 PR（分页；旧实现只取第一页 100 条）。"""
    items = []
    for page in range(1, limit_pages + 1):
        url = (f'https://api.github.com/search/issues?q=author:{USERNAME}+is:pr+is:merged'
               f'&per_page=100&page={page}')
        for attempt in range(3):
            try:
                r = requests.get(url, headers=HEADERS, timeout=30)
                if r.status_code == 200:
                    data = r.json()
                    break
            except requests.RequestException:
                pass
            time.sleep(2 * (attempt + 1))
        else:
            raise RuntimeError(f'search page {page} failed')
        page_items = data.get('items', [])
        if not page_items:
            break
        items.extend(page_items)
        if len(page_items) < 100:
            break
    return items


def get_pr_details(repo_full_name, pr_number):
    url = f'https://api.github.com/repos/{repo_full_name}/pulls/{pr_number}'
    r = requests.get(url, headers=HEADERS)
    r.raise_for_status()
    return r.json()


def get_pr_files(repo_full_name, pr_number):
    url = f'https://api.github.com/repos/{repo_full_name}/pulls/{pr_number}/files'
    r = requests.get(url, headers=HEADERS)
    r.raise_for_status()
    return r.json()


def sanitize_repo_name(repo_name):
    return repo_name.replace('/', '_').replace('-', '_')


def generate_pr_detail_markdown(pr_data, files_data):
    repo_name = pr_data['base']['repo']['full_name']
    repo_url = pr_data['base']['repo']['html_url']

    md = f"""# {pr_data['title']}

**PR 链接**: [{repo_name}#{pr_data['number']}]({pr_data['html_url']})
**状态**: Merged
**合并时间**: {pr_data['merged_at']}
**创建时间**: {pr_data['created_at']}
**作者**: [{pr_data['user']['login']}]({pr_data['user']['html_url']})

## 统计信息

- **新增行数**: {sum(f['additions'] for f in files_data)}
- **删除行数**: {sum(f['deletions'] for f in files_data)}
- **变更文件数**: {len(files_data)}
- **提交数**: {pr_data['commits']}

## 变更文件

| 文件 | 状态 | 新增 | 删除 |
|------|------|------|------|
"""
    status_map = {'added': 'NEW', 'modified': 'MOD', 'removed': 'DEL', 'renamed': 'REN'}
    for f in files_data:
        status = status_map.get(f['status'], f['status'])
        md += f"| `{f['filename']}` | {status} | +{f['additions']} | -{f['deletions']} |\n"

    body = pr_data['body'] if pr_data['body'] else '_No description_'
    md += f"""
## PR 描述

{body}

## 相关链接

- **源仓库**: [{repo_name}]({repo_url})
- **PR 链接**: {pr_data['html_url']}
- **Diff**: {pr_data['diff_url']}

---
*Auto-generated at {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC*
"""
    return md


def _pr_table(prs_by_repo):
    rows = []
    for repo_name, prs in sorted(prs_by_repo.items()):
        for pr in sorted(prs, key=lambda x: x['merged_at'], reverse=True):
            repo_url = pr['base']['repo']['html_url']
            rows.append(
                f"| [{repo_name}]({repo_url}) | [#{pr['number']}]({pr['html_url']}) | "
                f"{pr['title'].replace('|', chr(92) + '|')} | {pr['merged_at'][:10]} |"
            )
    return '\n'.join(rows)


def generate_pr_readme(core_by_repo, all_by_repo):
    """PR/README.md 只列第三方上游核心代码 PR；全量记录放 archive-all.md。"""
    core_total = sum(len(prs) for prs in core_by_repo.values())
    core_repos = len(core_by_repo)
    all_total = sum(len(prs) for prs in all_by_repo.values())
    today = datetime.utcnow().strftime('%Y-%m-%d %H:%M')

    md = f"""# Open Source PR Records

第三方上游仓库里、已合并的**核心代码 PR**（唯一对外数字）。

## Summary

- **核心代码 PR（第三方上游，已合并）**: {core_total}
- **仓库**: {core_repos}
- **统计截止**: {today} UTC

**口径**：作者本人提交、已在第三方仓库（非 {USERNAME}/*）合并、且改动了可观察运行行为的 PR；
计入 fix / feat / perf / 行为修复型 refactor；不计文档、docstring、注释、拼写、anchor、i18n、typing 注解、
纯格式化、纯 CI、纯测试、依赖升级、自有仓库 PR 与 fork 同步。

## PR List

| Repository | PR | Title | Merged |
|------------|-----|-------|--------|
{_pr_table(core_by_repo)}

## Archive

机器可读清单：[core-prs.json](./core-prs.json)。全部已合并 PR（含文档类与自有仓库）见 [archive-all.md](./archive-all.md) —— **不计入任何对外数字**。

## Auto Update

Updated daily via GitHub Actions at UTC 00:00.

Last updated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC

---

**GitHub**: [{USERNAME}](https://github.com/{USERNAME})
"""
    archive = f"""# Archive: all merged PRs

仅存档，不计入对外数字。核心代码口径见 [README.md](./README.md)。

- 全部已合并 PR：{all_total}
- 第三方上游核心代码 PR：{core_total}

| Repository | PR | Title | Merged |
|------------|-----|-------|--------|
{_pr_table(all_by_repo)}

Last updated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC
"""
    return md, archive


def generate_main_readme(prs_by_repo, total_prs):
    all_prs = []
    for prs in prs_by_repo.values():
        all_prs.extend(prs)
    recent_prs = sorted(all_prs, key=lambda x: x['merged_at'], reverse=True)[:5]

    md = f"""# Personal Knowledge Base

## Open Source Contributions

- **Total Merged PRs**: {total_prs}
- **Projects**: {len(prs_by_repo)}
- [View PR Records](./PR/README.md)

## Recent Contributions

| Repository | PR | Title | Date |
|------------|-----|-------|------|
"""
    for pr in recent_prs:
        repo_name = pr['base']['repo']['full_name']
        repo_url = pr['base']['repo']['html_url']
        title = pr['title'][:50] + ('...' if len(pr['title']) > 50 else '')
        md += f"| [{repo_name}]({repo_url}) | [#{pr['number']}]({pr['html_url']}) | {title} | {pr['merged_at'][:10]} |\n"

    md += """
## By Project

"""
    for repo_name, prs in sorted(prs_by_repo.items()):
        repo_url = prs[0]['base']['repo']['html_url']
        md += f"- **[{repo_name}]({repo_url})**: {len(prs)} PR(s)\n"

    md += f"""
## Auto Update

This repo is auto-updated via GitHub Actions daily.

Last updated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC

---

**GitHub**: [{USERNAME}](https://github.com/{USERNAME})
"""
    return md


def main():
    print("Starting PR auto-update...")

    prs = get_merged_prs()
    print(f"Found {len(prs)} merged PRs")

    prs_by_repo = defaultdict(list)
    core_by_repo = defaultdict(list)
    core_details = {}

    for pr in prs:
        parts = pr['repository_url'].split('/')
        owner = parts[-2]
        repo_name = parts[-1]
        repo_full_name = f"{owner}/{repo_name}"
        pr_number = pr['number']
        title = pr.get('title') or ''
        html = pr.get('html_url', '')
        repo_html = html.split('/pull/')[0] if '/pull/' in html else f'https://github.com/{repo_full_name}'
        # 轻量数据（来自 search 结果），全量清单只需要它，省掉每 PR 的 detail 请求
        light = {
            'number': pr_number,
            'title': title,
            'html_url': html,
            'merged_at': pr.get('closed_at') or '',
            'base': {'repo': {'url': pr['repository_url'], 'html_url': repo_html, 'full_name': repo_full_name}},
        }
        prs_by_repo[repo_full_name].append(light)

        # 核心口径：只查第三方上游（自有仓库一律不计）；标题先过一遍
        if repo_full_name.startswith(f'{USERNAME}/') or NON_CORE_TITLE.search(title):
            continue
        files_data = get_pr_files(repo_full_name, pr_number)
        if is_core_change(title, [f.get('filename', '') for f in files_data]):
            pr_data = get_pr_details(repo_full_name, pr_number)
            core_by_repo[repo_full_name].append(pr_data)
            core_details[(repo_full_name, pr_number)] = (pr_data, files_data)

    print("\nGenerating PR detail files (core only)...")
    for (repo_name, pr_number), (pr_data, files_data) in core_details.items():
        safe_name = sanitize_repo_name(repo_name)
        dir_path = f"PR/{safe_name}"
        os.makedirs(dir_path, exist_ok=True)
        file_path = f"{dir_path}/PR_{pr_number}.md"
        content = generate_pr_detail_markdown(pr_data, files_data)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  {file_path}")

    print("\nGenerating PR/README.md...")
    pr_readme, archive = generate_pr_readme(core_by_repo, prs_by_repo)
    os.makedirs('PR', exist_ok=True)
    with open('PR/README.md', 'w', encoding='utf-8') as f:
        f.write(pr_readme)
    with open('PR/archive-all.md', 'w', encoding='utf-8') as f:
        f.write(archive)

    core_json = {
        'generated_at': datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC'),
        'count': sum(len(v) for v in core_by_repo.values()),
        'repos': len(core_by_repo),
        'prs': [
            {
                'repo': repo_name,
                'number': pr['number'],
                'title': pr['title'],
                'url': pr['html_url'],
                'merged_at': pr['merged_at'],
            }
            for repo_name, prs in sorted(core_by_repo.items())
            for pr in sorted(prs, key=lambda x: x['merged_at'], reverse=True)
        ],
    }
    with open('PR/core-prs.json', 'w', encoding='utf-8') as f:
        json.dump(core_json, f, ensure_ascii=False, indent=2)

    print(f"Done! core={core_json['count']} repos={core_json['repos']} (README.md 由 generate_readme.py 生成)")


if __name__ == '__main__':
    main()
