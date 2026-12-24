<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner.svg">
    <img src="./assets/banner-light.svg" alt="Qian Jiahong · Security × AI" width="100%">
  </picture>
</p>

<p align="center">
  <a href="#now"><kbd>Now</kbd></a>
  <a href="#tracks"><kbd>Tracks</kbd></a>
  <a href="#proof"><kbd>Explainable fixes</kbd></a>
  <a href="#recent"><kbd>Recently merged</kbd></a>
  <a href="#resumes"><kbd>Resumes</kbd></a>
  <a href="#projects"><kbd>Projects</kbd></a>
  <a href="#stack"><kbd>Stack</kbd></a>
  <a href="#contact"><kbd>Contact</kbd></a>
  &nbsp;│&nbsp;
  <a href="README.md">中文</a>
</p>

<a id="now"></a>

## 🧭 Now

**Qian Jiahong** · Shanghai · B.Sc. · Available immediately

Started in information security; the last two years went into the engineering side of AI systems — **finding defects in real upstream repositories and shipping the fix**, not only making my own projects run. Every claim below links to a PR you can open.

> **64** merged core-code PRs in third-party upstream repos · **31** repositories · each clickable ([scope and full list](./PR/README.md); behavior-changing code only, excluding docs, docstrings, i18n, CI and self-owned repos)

<a id="tracks"></a>

## 🧩 Three tracks

One skill set, split into three application lines. Each resume is **one page**: same factual baseline, different emphasis.

| Track | Positioning | Anchor evidence | PDF |
| --- | --- | --- | :---: |
| 🛡️ **Agent Security** | Writes scanners, and knows where agent runtimes break | pentestagent · strix · trivy · zaproxy · bearer · DefectDojo · SkillEvaluator | [PDF](./directions/agent-security/resume.pdf) |
| 🤖 **Embodied AI** | Makes a realtime ASR→LLM→TTS pipeline work, then fixes the framework | pipecat · agent-framework · FoldMobileGym | [PDF](./directions/embodied-ai/resume.pdf) |
| ⚙️ **AI Infra** | Finds defects where quantization, operators and serving meet | llm-compressor · TransformerEngine · peft · neural-compressor | [PDF](./directions/ai-infra/resume.pdf) |

<a id="proof"></a>

## 🎯 Three fixes worth explaining

No "participated in" / "responsible for" — here is the problem, how it was located, and what the fix changed.

> **`pipecat-ai/pipecat` #6575** — MLX Whisper streaming emitted the same speech segment repeatedly. Filtering candidates by compression ratio turned a "sometimes" speech hallucination into a decidable check; more core fixes in the same framework cover await semantics, percentage/currency parsing, and UTF-8 config I/O.

> **`NVIDIA/TransformerEngine` #3891** — The fused `cross_entropy` computed a zero denominator when an entire block was `-inf`, turning the loss into NaN and poisoning training. Keeping the denominator finite means an extreme batch no longer kills the run.

> **`vllm-project/llm-compressor` #3557** — The GLM MoE router score function was hardcoded, so switching `model_type` silently mismatched the quantization config. Inferring it from the model type removed the manual workaround.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pr-activity.svg">
    <img src="./assets/pr-activity-light.svg" alt="Core-code merged PRs by upstream repository" width="100%">
  </picture>
</p>

<a id="recent"></a>

## 🕒 Recently merged

The six latest core-code merges in third-party upstream repos — what was actually being changed this week.

| Repository | PR | Title | Merged |
| --- | :---: | --- | :---: |
| [intel/auto-round](https://github.com/intel/auto-round) | [#2807](https://github.com/intel/auto-round/pull/2807) | fix: keep the model bias dtype for MX quantized layers and cast bias in forward | 12/24 |
| [GH05TCREW/pentestagent](https://github.com/GH05TCREW/pentestagent) | [#123](https://github.com/GH05TCREW/pentestagent/pull/123) | fix(scope): check hosts embedded in terminal command strings | 12/23 |
| [vllm-project/llm-compressor](https://github.com/vllm-project/llm-compressor) | [#3575](https://github.com/vllm-project/llm-compressor/pull/3575) | fix(core): make a repeat initialize() a no-op that returns [] | 12/18 |
| [ROCm/rocm-libraries](https://github.com/ROCm/rocm-libraries) | [#16702](https://github.com/ROCm/rocm-libraries/pull/16702) | fix(rpp): drop the profiling API that was never defined | 12/15 |
| [NaiboWang/FoldMobileGym](https://github.com/NaiboWang/FoldMobileGym) | [#1](https://github.com/NaiboWang/FoldMobileGym/pull/1) | fix(tools): regression script creates the artifacts parent before allocating output | 11/28 |
| [vllm-project/compressed-tensors](https://github.com/vllm-project/compressed-tensors) | [#1038](https://github.com/vllm-project/compressed-tensors/pull/1038) | fix(config): read and write model config JSON as UTF-8 | 11/27 |

<p align="center">
  <a href="./PR/README.md"><img src="https://img.shields.io/badge/📊_per_PR_records-all_clickable-10B981?style=for-the-badge&logo=github&logoColor=white" alt="PR records"></a>
</p>

<a id="resumes"></a>

## 📄 Resumes

| Version | Emphasis | Files |
| --- | --- | :---: |
| General | Security × AI overview | [HTML](./resume.en.html) · [中文 PDF](./简历%20钱佳宏.pdf) · [EN PDF](./Resume%20Qian%20Jiahong.pdf) |
| Agent Security | Agent runtime boundaries, SAST+LLM cascade, vuln management | [HTML](./directions/agent-security/resume.html) · [PDF](./directions/agent-security/resume.pdf) |
| Embodied AI | Speech pipeline, multi-agent orchestration, Isaac Lab | [HTML](./directions/embodied-ai/resume.html) · [PDF](./directions/embodied-ai/resume.pdf) |
| AI Infra | Quantization, operator numerics, vLLM serving | [HTML](./directions/ai-infra/resume.html) · [PDF](./directions/ai-infra/resume.pdf) |

<sub>Layout, factual baseline and how to add a new track: [directions/README.md](./directions/README.md).</sub>

<a id="projects"></a>

## 📌 Projects

| Project | What it does | Status |
| --- | --- | :---: |
| **[intel/auto-round](https://github.com/intel/auto-round)** | Upstream contributions to the LLM quantization / inference optimization toolkit: 16 merged PRs (8 core), covering fused Triton kernels, quantization parameters and cross-platform I/O | Upstream contributor |
| **[pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat)** | Upstream contributions to the real-time voice / multimodal Agent framework: 15 merged PRs (11 core), covering ASR post-processing, flow await semantics, percentage/currency parsing and UTF-8 I/O | Upstream contributor |
| **[HOS-LS](https://github.com/lxcxjxhx/HOS-LS)** | AI-driven code security analysis and attack-chain reasoning: rule pre-filter → multi-agent semantic review → AST evidence anchoring | Submitted to the company delivery platform |
| **[HOS_SKILL_WORKFLOW](https://github.com/lxcxjxhx/HOS_SKILL_WORKFLOW)** | Prompt factory for HOS workflows: task orchestration, prompt assets, rerunnable templates | Maintained |
| **[HOS-MATCH-PROJECT](https://github.com/lxcxjxhx/HOS-MATCH-PROJECT)** | Intel AI competition: Qwen2.5 + knowledge graph threat detection and visualization | Award-winning |
| **[BOS-NI](https://github.com/lxcxjxhx/BOS-NI)** | Security-operations documentation knowledge base (from the NSFOCUS internship) | Internal → public |

<a id="stack"></a>

## 🧰 Stack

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

<a id="contact"></a>

## 📬 Contact

**Shanghai, China** · [+86 199 2105 7118](tel:+8619921057118) · [aqfxz_zh@qq.com](mailto:aqfxz_zh@qq.com) · CSDN **[Security Hyacinth](https://security-hyacinth.blog.csdn.net/)** — 1,467 original posts · 12+ structured columns

<p align="center">
  <a href="https://github.com/lxcxjxhx"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
  <a href="https://security-hyacinth.blog.csdn.net/"><img src="https://img.shields.io/badge/CSDN-FC5531?style=for-the-badge&logo=c&logoColor=white" alt="CSDN"></a>
  <a href="https://pypi.org/user/security_hyacinth/"><img src="https://img.shields.io/badge/PyPI-3775A9?style=for-the-badge&logo=pypi&logoColor=white" alt="PyPI"></a>
  <a href="https://huggingface.co/lxcxjxhx"><img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face"></a>
  <a href="./Resume%20Qian%20Jiahong.pdf"><img src="https://img.shields.io/badge/Resume-PDF-0A84FF?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Resume"></a>
</p>

---

<p align="center">
  <sub>README, banner and charts are generated by GitHub Actions from the GitHub API · last updated 2026-12-24</sub><br>
  <img src="https://komarev.com/ghpvc/?username=lxcxjxhx&style=flat-square&color=0A84FF" alt="Profile Views">
</p>
