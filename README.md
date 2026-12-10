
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
  <a href="#s-resume"><kbd>简历</kbd></a>
  <a href="#s-projects"><kbd>项目</kbd></a>
  <a href="#s-stack"><kbd>技术栈</kbd></a>
  <a href="#s-writing"><kbd>写作</kbd></a>
  <a href="#s-contact"><kbd>联系</kbd></a>
  &nbsp;│&nbsp;
  <a href="README.en.md">English</a>
</p>

<a id="s-now"></a>

## 🧭 现在

**钱佳宏 / Qian Jiahong** · 上海 · 本科 · 随时到岗

信息安全起手，这两年把重心压在 AI 系统的工程侧：**在真实上游仓库里定位缺陷并提交修复**，而不是只在自己项目里跑通。下面每一条都带可点开的 PR 链接，能不能改、改到了哪一层，点进去就能核对。

<a id="s-tracks"></a>

## 🧩 三个方向

同一套能力，按三条投递线拆开写。每份都是**一页纸**，事实口径一致、叙事不同。

<table>
  <tr>
    <td width="33%" valign="top" align="center">
      <h3>🛡️ Agent Security</h3>
      <sub>Agent 运行时 · 工具边界 · 代码安全</sub>
      <p align="left">
        MCP / skill 沙箱隔离与参数校验<br>
        渗透测试 Agent 与扫描器上游修复<br>
        SAST → 多 Agent 语义复核 → AST 证据固定<br>
        等保 / 防火墙 / WAF 交付经验
      </p>
      <p><a href="./directions/agent-security/resume.pdf"><img src="https://img.shields.io/badge/简历-PDF-38bdf8?style=flat-square" alt="PDF"></a>
      <a href="./directions/agent-security/resume.html"><img src="https://img.shields.io/badge/源码-HTML-64748b?style=flat-square" alt="HTML"></a></p>
    </td>
    <td width="33%" valign="top" align="center">
      <h3>🤖 Embodied AI</h3>
      <sub>实时语音 · 多模态 · 端侧部署</sub>
      <p align="left">
        pipecat 实时语音管道（ASR→LLM→TTS）<br>
        Whisper 分段幻觉、await 语义类修复<br>
        多 Agent 编排导出与可观测性<br>
        Isaac Lab / GUI Agent 评测环境
      </p>
      <p><a href="./directions/embodied-ai/resume.pdf"><img src="https://img.shields.io/badge/简历-PDF-a78bfa?style=flat-square" alt="PDF"></a>
      <a href="./directions/embodied-ai/resume.html"><img src="https://img.shields.io/badge/源码-HTML-64748b?style=flat-square" alt="HTML"></a></p>
    </td>
    <td width="33%" valign="top" align="center">
      <h3>⚙️ AI Infra</h3>
      <sub>量化压缩 · 算子数值 · 推理服务</sub>
      <p align="left">
        llm-compressor recipe 与 MoE 路由<br>
        融合算子数值边界（-inf → NaN 链路）<br>
        LoRA merge dtype、量化基线修正<br>
        vLLM 生产部署与显存 / 吞吐调优
      </p>
      <p><a href="./directions/ai-infra/resume.pdf"><img src="https://img.shields.io/badge/简历-PDF-34d399?style=flat-square" alt="PDF"></a>
      <a href="./directions/ai-infra/resume.html"><img src="https://img.shields.io/badge/源码-HTML-64748b?style=flat-square" alt="HTML"></a></p>
    </td>
  </tr>
</table>

<a id="s-proof"></a>

## 🎯 三条能说清细节的修复

挑三条不靠"参与 / 负责"就能判断含金量的：问题在哪、怎么定位、改完影响什么。

> **`pipecat-ai/pipecat` #6575** — MLX Whisper 流式解码会把同一段语音重复吐出来。按压缩比过滤候选分段，把语音幻觉从"偶发"变成"可判定"；同框架另有 await 语义、可选依赖边界等 14 条修复。

> **`NVIDIA/TransformerEngine` #3891** — 融合 `cross_entropy` 在整块输入为 `-inf` 时，分母算出 0，loss 直接变 NaN 并污染后续训练。改为保持分母有限值，使极端 batch 不再炸训练。

> **`vllm-project/llm-compressor` #3557** — GLM 系 MoE 的 router score function 写死，换 `model_type` 后量化配置错配。改为按模型类型推断打分函数，配方不再需要人工兜底。

<p align="center">
  <img src="./assets/pr-activity.svg" alt="上游仓库合并 PR 分布" width="100%">
</p>

<p align="center">
  <sub>543 条已合并 PR · 其中上游 105 条 / 47 个仓库 · 数字由 Actions 每日从 GitHub API 重算</sub><br>
  <a href="./PR/README.md"><img src="https://img.shields.io/badge/📊_逐条_PR_记录-全部可点开-10B981?style=for-the-badge&logo=github&logoColor=white" alt="PR records"></a>
</p>

<a id="s-resume"></a>

## 📄 简历

| 版本 | 叙事重心 | 文件 |
| --- | --- | :---: |
| 通用版（中文 / English） | 安全 × AI 全景 | [HTML](./resume.html) · [PDF](./简历%20钱佳宏.pdf) · [EN PDF](./Resume%20Qian%20Jiahong.pdf) |
| Agent Security | Agent 运行时边界、SAST+LLM 级联、漏洞管理 | [HTML](./directions/agent-security/resume.html) · [PDF](./directions/agent-security/resume.pdf) |
| Embodied AI | 实时语音链路、多 Agent 编排、Isaac Lab | [HTML](./directions/embodied-ai/resume.html) · [PDF](./directions/embodied-ai/resume.pdf) |
| AI Infra | 量化压缩、算子数值、vLLM 训推 | [HTML](./directions/ai-infra/resume.html) · [PDF](./directions/ai-infra/resume.pdf) |

<sub>目录结构、事实口径与「加一个新方向」的流程：[directions/README.md](./directions/README.md)。</sub>

<a id="s-projects"></a>

## 📌 项目

| 项目 | 在做什么 | 状态 |
| --- | --- | :---: |
| **[HOS-LS](https://github.com/lxcxjxhx/HOS-LS)** | AI 驱动的代码安全分析与攻击链推理：规则先筛 → 多 Agent 语义复核 → AST 证据固定 | 已提交公司交付平台 |
| **[HOS_SKILL_WORKFLOW](https://github.com/lxcxjxhx/HOS_SKILL_WORKFLOW)** | HOS 工作流提示词工厂：任务编排、Prompt 资产化、可复跑模板 | 持续维护 |
| **[HOS-MATCH-PROJECT](https://github.com/lxcxjxhx/HOS-MATCH-PROJECT)** | Intel AI 竞赛：Qwen2.5 + 知识图谱的威胁检测与可视化 | 获奖项目 |
| **[BOS-NI](https://github.com/lxcxjxhx/BOS-NI)** | 安全运营文档知识库（绿盟实习期间沉淀） | 内部转公开 |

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

<a id="s-writing"></a>

## ✍️ 写作

CSDN **[Security Hyacinth](https://security-hyacinth.blog.csdn.net/)** — AI 与信息安全的交界处，写可复现的东西。**1,467 篇原创 · 12+ 系统化专栏**，覆盖 CTF 国赛题解、vLLM 生产部署、MCP 工程与 LLM 系统设计。

<a id="s-contact"></a>

## 📬 联系

**上海** · [+86 199 2105 7118](tel:+8619921057118) · [aqfxz_zh@qq.com](mailto:aqfxz_zh@qq.com)

<p align="center">
  <a href="https://github.com/lxcxjxhx"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
  <a href="https://security-hyacinth.blog.csdn.net/"><img src="https://img.shields.io/badge/CSDN-FC5531?style=for-the-badge&logo=c&logoColor=white" alt="CSDN"></a>
  <a href="https://pypi.org/user/security_hyacinth/"><img src="https://img.shields.io/badge/PyPI-3775A9?style=for-the-badge&logo=pypi&logoColor=white" alt="PyPI"></a>
  <a href="https://huggingface.co/lxcxjxhx"><img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face"></a>
  <a href="./Resume%20Qian%20Jiahong.pdf"><img src="https://img.shields.io/badge/Resume-PDF-0A84FF?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Resume"></a>
</p>

---

<p align="center">
  <sub>README / 横幅 / 图表均由 GitHub Actions 从 GitHub API 自动生成 · 最后更新 2026-12-10 09:04 UTC</sub><br>
  <img src="https://komarev.com/ghpvc/?username=lxcxjxhx&style=flat-square&color=0A84FF" alt="Profile Views">
</p>
