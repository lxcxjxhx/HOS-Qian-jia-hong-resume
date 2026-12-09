#!/usr/bin/env python3
"""
自动生成 README.md 的脚本
从各个数据源获取最新信息并更新 README
"""

import requests
import base64
from datetime import datetime
import os

# 配置
GITHUB_TOKEN = os.environ.get('GITHUB_TOKEN')
GITHUB_USERNAME = 'lxcxjxhx'
HEADERS = {'Authorization': f'token {GITHUB_TOKEN}'} if GITHUB_TOKEN else {}


def get_github_stats():
    """获取 GitHub 统计数据"""
    stats = {
        'total_commits': 0,
        'total_repos': 0,
        'total_prs': 0,
        'total_stars': 0,
        'pinned_repos': []
    }
    
    if not GITHUB_TOKEN:
        return stats
    
    # 获取用户信息
    r = requests.get(f'https://api.github.com/users/{GITHUB_USERNAME}', headers=HEADERS)
    if r.status_code == 200:
        user_data = r.json()
        stats['total_repos'] = user_data.get('public_repos', 0)
    
    # 获取仓库列表
    r = requests.get(f'https://api.github.com/users/{GITHUB_USERNAME}/repos?per_page=100', headers=HEADERS)
    if r.status_code == 200:
        repos = r.json()
        stats['total_stars'] = sum(repo.get('stargazers_count', 0) for repo in repos)
        
        # 获取置顶仓库（通过 GraphQL API）
        query = """
        query {
            user(login: "lxcxjxhx") {
                pinnedItems(first: 6, types: REPOSITORY) {
                    nodes {
                        ... on Repository {
                            name
                            description
                            url
                            stargazerCount
                            primaryLanguage {
                                name
                                color
                            }
                        }
                    }
                }
            }
        }
        """
        r = requests.post('https://api.github.com/graphql', 
                         json={'query': query}, 
                         headers=HEADERS)
        if r.status_code == 200:
            data = r.json()
            pinned = data.get('data', {}).get('user', {}).get('pinnedItems', {}).get('nodes', [])
            stats['pinned_repos'] = pinned
    
    # 获取年度贡献数
    r = requests.get(f'https://github-contributions-api.jogruber.de/v4/{GITHUB_USERNAME}')
    if r.status_code == 200:
        contrib_data = r.json()
        if 'contributions' in contrib_data:
            # 获取最近一年的贡献
            current_year = datetime.now().year
            year_contribs = [c for c in contrib_data['contributions'] 
                           if c.get('date', '').startswith(str(current_year))]
            stats['total_commits'] = sum(c.get('count', 0) for c in year_contribs)
    
    return stats


def get_pypi_stats():
    """获取 PyPI 包统计"""
    stats = {
        'total_packages': 0,
        'packages': []
    }
    
    r = requests.get(f'https://pypi.org/pypi/security_hyacinth/json')
    # 这个 API 不支持用户级别查询，需要通过其他方式
    # 暂时返回占位数据
    stats['total_packages'] = 7  # 根据原 README
    return stats


def get_pr_count():
    """获取已合并 PR 数量。

    search/issues 默认每页 30 条，靠 len(items) 数会严重低估；
    这里直接读返回体里的 total_count —— 与 update_pr_workflow.py 的口径一致。
    """
    if not GITHUB_TOKEN:
        return 0

    r = requests.get(
        f'https://api.github.com/search/issues?q=author:{GITHUB_USERNAME}+is:pr+is:merged&per_page=1',
        headers=HEADERS
    )
    if r.status_code == 200:
        return r.json().get('total_count', 0)
    return 0


def get_contributed_repo_count():
    """已合并 PR 涉及的仓库数。

    原版 README 里写的是 len(pinned_repos)，那是 GitHub 置顶仓库数（上限 6），
    与"涉及项目"毫无关系，会渲染成 "6+" 这种假数字。这里按真实 PR 归属去重统计。
    """
    if not GITHUB_TOKEN:
        return 0

    repos = set()
    page = 1
    while page <= 10:
        r = requests.get(
            f'https://api.github.com/search/issues?q=author:{GITHUB_USERNAME}+is:pr+is:merged'
            f'&per_page=100&page={page}',
            headers=HEADERS
        )
        if r.status_code != 200:
            break
        items = r.json().get('items', [])
        if not items:
            break
        for it in items:
            parts = it.get('repository_url', '').split('/')
            if len(parts) >= 2:
                repos.add(f'{parts[-2]}/{parts[-1]}')
        if len(items) < 100:
            break
        page += 1
    return len(repos)


def generate_readme():
    """生成 README 内容"""
    github_stats = get_github_stats()
    pypi_stats = get_pypi_stats()
    pr_count = get_pr_count()
    repo_count = get_contributed_repo_count()
    
    current_date = datetime.now().strftime('%B %Y')
    
    readme = f"""
<p align="center">
  <img src="./assets/banner.svg" alt="钱佳宏 · 信息安全 × AI 双域实践者" width="100%" />
</p>

<p align="center">
  <a href="#s-now"><kbd>现在</kbd></a>
  <a href="#s-stats"><kbd>数字</kbd></a>
  <a href="#s-resume"><kbd>简历</kbd></a>
  <a href="#s-upstream"><kbd>开源上游</kbd></a>
  <a href="#s-projects"><kbd>项目</kbd></a>
  <a href="#s-stack"><kbd>技术栈</kbd></a>
  <a href="#s-writing"><kbd>写作</kbd></a>
  <a href="#s-honors"><kbd>荣誉</kbd></a>
  <a href="#s-contact"><kbd>联系</kbd></a>
  &nbsp;│&nbsp;
  <a href="README.en.md">English</a>
</p>

<a id="s-now"></a>

## 🧭 现在

**钱佳宏 / Qian Jiahong** · 上海 · 本科 · 随时到岗

信息安全起手，这两年把重心压在 AI 系统的工程侧：在真实上游仓库里定位缺陷并提交修复，而不是只在自己项目里跑通。

同一套能力，按三个方向投递：**Agent Security**（Agent 运行时与工具边界）· **Embodied AI**（实时语音 / 多模态链路）· **AI Infra**（量化压缩 / 算子数值 / 推理服务）。

<p align="center">
  <img src="https://img.shields.io/badge/阿里云-专家博主-FF6A00?style=flat-square&logo=alibabacloud&logoColor=white" alt="阿里云专家博主" />
  <img src="https://img.shields.io/badge/华为云-专家博主-C7000B?style=flat-square&logo=huawei&logoColor=white" alt="华为云专家博主" />
  <img src="https://img.shields.io/badge/腾讯云-创作之星-0052D9?style=flat-square&logo=tencentqq&logoColor=white" alt="腾讯云创作之星" />
  <img src="https://img.shields.io/badge/中美创客大赛-特等奖-FFD700?style=flat-square&logo=award&logoColor=white" alt="中美创客特等奖" />
</p>

<a id="s-stats"></a>

## 📊 数字

| 已合并 PR | 触达仓库 | 年度 GitHub 贡献 | PyPI 发布包 |
| :---: | :---: | :---: | :---: |
| **{pr_count}** | **{repo_count}** | **{github_stats['total_commits']}** | **{pypi_stats['total_packages']}** |

<sub>PR 数字取自 GitHub 搜索（`author:{GITHUB_USERNAME} is:pr is:merged`），每次自动更新；逐条记录见 [PR/README.md](./PR/README.md)。</sub>

<a id="s-resume"></a>

## 📄 简历中心

同一份事实口径，四份不同叙事重心的一页纸。方向版按 JD 直接取用。

| 版本 | 叙事重心 | HTML | PDF |
| --- | --- | --- | :---: |
| 通用版 | 安全 × AI 全景 | [resume.html](./resume.html) | [PDF](./简历%20钱佳宏.pdf) |
| AI 安全 / 智能体安全 | Agent 运行时边界、SAST+LLM 级联、漏洞管理 | [agent-security](./directions/agent-security/resume.html) | [PDF](./directions/agent-security/resume.pdf) |
| 具身智能 / 实时多模态 Agent | 实时语音链路、多 Agent 编排、Isaac Lab | [embodied-ai](./directions/embodied-ai/resume.html) | [PDF](./directions/embodied-ai/resume.pdf) |
| AI Infra | 量化压缩、算子数值、vLLM 训推 | [ai-infra](./directions/ai-infra/resume.html) | [PDF](./directions/ai-infra/resume.pdf) |

<sub>目录结构、事实口径与「加一个新方向」的流程：[directions/README.md](./directions/README.md)。</sub>

<a id="s-upstream"></a>

## 🔓 开源上游

在别人的仓库里改代码，比在自己仓库里堆 feature 难：要读上下文、守风格、过 review。以下都已在主干合并。

| 上游仓库 | 合并 PR | 改的是哪一层 |
| --- | :---: | --- |
| [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | 15 | 实时语音 Agent 框架：ASR 后处理、flow 事件与 await 语义、可选依赖边界 |
| [vllm-project/llm-compressor](https://github.com/vllm-project/llm-compressor) | 11 | 量化 recipe 流水线、MoE 路由打分函数推断、配置与编码健壮性 |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | 8 | 多 Agent 编排导出、可观测性埋点、CLI 入口一致性 |
| [intel/neural-compressor](https://github.com/intel/neural-compressor) | 5 | 自动调优相对损失基线、文件 IO 资源管理 |
| [huggingface/peft](https://github.com/huggingface/peft) | 3 | LoRA delta 权重死代码、merge 时 dtype 一致性 |
| [pytorch/torchtitan](https://github.com/pytorch/torchtitan) | 3 | 训练脚本静态检查基线、未使用全局声明 |

<p align="center">
  <a href="./PR/README.md"><img src="https://img.shields.io/badge/📊_全部_PR_记录-{pr_count}_merged-10B981?style=for-the-badge&logo=github&logoColor=white" alt="PR records" /></a>
</p>

<sub>另有 trivy、zaproxy、bearer、DefectDojo、checksec、NVIDIA TransformerEngine、oneDNN、OpenVINO、Isaac Lab、LlamaFactory、ms-swift 等上游合并记录，均为可点开的 PR 链接。</sub>

<a id="s-projects"></a>

## 📌 项目

| 项目 | 一句话 | 关键点 |
| --- | --- | --- |
| **[HOS-LS](https://github.com/{GITHUB_USERNAME}/HOS-LS)** | AI 驱动的代码安全分析与攻击链推理 | 静态规则先筛 → 多 Agent 语义复核 → AST 证据固定；已提交公司工程交付工具平台 |
| **[HOS_SKILL_WORKFLOW](https://github.com/{GITHUB_USERNAME}/HOS_SKILL_WORKFLOW)** | HOS 工作流提示词工厂 | LLM 任务编排、Prompt 资产化、可复跑的工作流模板 |

| 其他仓库 | 说明 |
| --- | --- |
| [HOS-MATCH-PROJECT](https://github.com/{GITHUB_USERNAME}/HOS-MATCH-PROJECT) | Intel AI 竞赛 · Qwen2.5 + 知识图谱的威胁检测与可视化 |
| [BOS-FS](https://github.com/{GITHUB_USERNAME}/BOS-FS) | 前端工具链与组件实验场 |
| [BOS-NI](https://github.com/{GITHUB_USERNAME}/BOS-NI) | 安全运营文档知识库（绿盟实习期间沉淀） |
| [HOS-Qian-jia-hong-resume](https://github.com/{GITHUB_USERNAME}/HOS-Qian-jia-hong-resume) | 当前仓库 · 简历与成就档案，README 由 Actions 自动更新 |

<a id="s-stack"></a>

## 🧰 技术栈

| 层 | 用什么 |
| --- | --- |
| 语言 | Python（主）· C / C++（读补丁、改算子）· TypeScript · Go / Java（上游修补） |
| AI / LLM | PyTorch · vLLM · PEFT / LoRA · llm-compressor · OpenVINO · MCP · RAG · 多 Agent 编排 |
| 安全 | Nmap · Burp Suite · IDA / radare2 · Frida · Semgrep 规则 · WAF 策略 · 等保实施 |
| 工程 | Docker · GitHub Actions · FastAPI · React / Taro · uv · CUDA / WSL2 环境排障 |

<a id="s-writing"></a>

## ✍️ 写作

CSDN **Security Hyacinth** — AI 与信息安全的交界处，写可复现的东西。

| 原创 | 访问 | 点赞 | 粉丝 | 收藏 | 评论 | 代码片 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1,467** | 1.2M | 20K+ | 3,312 | 19,544 | 347 | 977 |

| 专栏 | 篇数 | 性质 |
| --- | :---: | --- |
| HOS-CTF \\| 从入门到国赛的攻防之路 2026 | 20 | 🔒 付费专栏 |
| vLLM 生产级 LLM 推理引擎实战（2026） | 70 | 🏭 生产级实战 |
| MCP 工程实战：构建可控的 AI 工具与 Agent 系统 | 69 | 📐 系统化教程 |
| HOS-AI \\| 大模型系统工程 × AI 变现实战 | 150 | ⭐ 核心专栏 |
| 日学日新 · HF/MS 模型进化录 | 45 | 🔄 持续更新 |
| 如果夜神月学会 AIx信安：77 个技术脑洞 | 76 | 💡 创意系列 |
| L 的 AIx信安推理：76 次防御与溯源基拉 | 76 | 💡 创意系列 |
| HOS 工程急救库 \\| Git·Python·AI 环境问题速查 | 41 | 🔧 工具速查 |
| 专业帮助文档特辑：即用模板与专家解决方案 | 40 | 📋 实用模板 |
| 2025 大模型 + AIGC | 165 | 📦 归档 |
| 2025 信息安全 CTF 全题型 & 题解 | 160 | 📦 归档 |
| 个人思考分享（安全风信子精选专栏） | 13 | 💎 精选 |

<p align="center">
  <a href="https://security-hyacinth.blog.csdn.net/"><img src="https://img.shields.io/badge/→_阅读全文-FC5531?style=for-the-badge&logo=c&logoColor=white" alt="CSDN Blog" /></a>
</p>

<a id="s-honors"></a>

## 🏆 荣誉与认证

| 类别 | 内容 |
| --- | --- |
| 🥇 竞赛 | 中美青年创客大赛**特等奖**、Intel AI 竞赛、多项国家级 / 省级创新大赛 |
| 📜 认证 | 阿里云专家博主、华为云专家博主、腾讯云创作之星、Intel AI 系列、携程技术系列、CET-4 / CET-6、网络安全应急响应（中级） |
| ✍️ 分享 | CSDN 1,467 篇原创、12+ 系统化专栏，记录 AI × Security 的实战与踩坑 |
| 🔓 开源 | PyPI {pypi_stats['total_packages']} 个包、年度 {github_stats['total_commits']} 次 GitHub 贡献、Hugging Face 微调模型 |

**在做的方向**

| 领域 | 具体在做什么 |
| --- | --- |
| 🧠 LLM Applications | Qwen2.5 / LLaMA 微调与本地部署、多 Agent 系统、Prompt 工程、vLLM 生产部署、MCP |
| 🛡️ Cybersecurity | CTF 国赛级实战、红队自动化工具、AI 驱动代码安全分析、攻击链推理 |
| ⚙️ AI Infra | 量化与蒸馏、算子数值正确性、推理服务调优、CUDA / WSL2 环境治理 |
| 🌐 Full-Stack | React + Taro 前端、FastAPI 后端，中小型 Web 与小程序 |
| 🏥 Healthcare AI | 非临床视角的对话系统与语音交互探索 |

<a id="s-contact"></a>

## 📬 联系

| 城市 | 上海，中国 | 电话 | +86 199 2105 7118 |
| --- | --- | --- | --- |
| 邮箱 | [aqfxz_zh@qq.com](mailto:aqfxz_zh@qq.com) | 简历 | [中文](./简历%20钱佳宏.pdf) · [English](./Resume%20Qian%20Jiahong.pdf) |
| GitHub | [lxcxjxhx](https://github.com/{GITHUB_USERNAME}) | CSDN | [Security Hyacinth](https://security-hyacinth.blog.csdn.net/) |
| PyPI | [security_hyacinth](https://pypi.org/user/security_hyacinth/) | Hugging Face | [{GITHUB_USERNAME}](https://huggingface.co/{GITHUB_USERNAME}) |

<p align="center">
  <a href="https://github.com/{GITHUB_USERNAME}"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://security-hyacinth.blog.csdn.net/"><img src="https://img.shields.io/badge/CSDN-FC5531?style=for-the-badge&logo=c&logoColor=white" alt="CSDN" /></a>
  <a href="https://pypi.org/user/security_hyacinth/"><img src="https://img.shields.io/badge/PyPI-3775A9?style=for-the-badge&logo=pypi&logoColor=white" alt="PyPI" /></a>
  <a href="https://huggingface.co/{GITHUB_USERNAME}"><img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face" /></a>
</p>

---

<p align="center">
  <sub>README 由 GitHub Actions 自动生成，英文版自动同步 · 最后更新 {datetime.now().strftime('%Y-%m-%d %H:%M')} UTC</sub><br/>
  <img src="https://komarev.com/ghpvc/?username={GITHUB_USERNAME}&style=flat-square&color=0A84FF" alt="Profile Views" />
</p>
"""
    
    return readme


if __name__ == '__main__':
    readme_content = generate_readme()
    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme_content)
    print("✅ README.md 已生成")
