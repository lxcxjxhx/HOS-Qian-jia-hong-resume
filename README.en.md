<p align="center">
  <img src="./assets/banner.svg" alt="Qian Jiahong · Security × AI" width="100%" />
</p>

<p align="center">
  <a href="#now"><kbd>Now</kbd></a>
  <a href="#numbers"><kbd>Numbers</kbd></a>
  <a href="#resumes"><kbd>Resumes</kbd></a>
  <a href="#upstream"><kbd>Upstream</kbd></a>
  <a href="#projects"><kbd>Projects</kbd></a>
  <a href="#stack"><kbd>Stack</kbd></a>
  <a href="#writing"><kbd>Writing</kbd></a>
  <a href="#honors"><kbd>Honors</kbd></a>
  <a href="#contact"><kbd>Contact</kbd></a>
  &nbsp;│&nbsp;
  <a href="README.md">中文</a>
</p>

<a id="now"></a>

## 🧭 Now

**Qian Jiahong** · Shanghai · B.Sc. · Available immediately

Started in information security, spent the last two years on the engineering side of AI systems: finding and fixing defects in real upstream repositories rather than only shipping features in my own.

The same skill set, framed for three tracks: **Agent Security** (agent runtime and tool boundaries) · **Embodied AI** (realtime speech / multimodal pipelines) · **AI Infra** (quantization, operator numerics, inference serving).

<p align="center">
  <img src="https://img.shields.io/badge/Alibaba%20Cloud-Expert%20Blogger-FF6A00?style=flat-square&logo=alibabacloud&logoColor=white" alt="Alibaba Cloud Expert Blogger" />
  <img src="https://img.shields.io/badge/Huawei%20Cloud-Expert%20Blogger-C7000B?style=flat-square&logo=huawei&logoColor=white" alt="Huawei Cloud Expert Blogger" />
  <img src="https://img.shields.io/badge/Tencent%20Cloud-Creator%20Star-0052D9?style=flat-square&logo=tencentqq&logoColor=white" alt="Tencent Cloud Creator Star" />
  <img src="https://img.shields.io/badge/China--US%20Maker-1st%20Prize-FFD700?style=flat-square&logo=award&logoColor=white" alt="China-US Maker Competition" />
</p>

<a id="numbers"></a>

## 📊 Numbers

| Merged PRs | Repos reached | GitHub contributions / yr | PyPI packages |
| :---: | :---: | :---: | :---: |
| **534** | **56** | **3900** | **7** |

<sub>PR counts come from a GitHub search (`author:lxcxjxhx is:pr is:merged`) and refresh automatically; per-PR records live in [PR/README.md](./PR/README.md).</sub>

<a id="resumes"></a>

## 📄 Resume Center

One factual baseline, four one-page resumes with different narrative emphasis. Pick the track that matches the JD.

| Version | Emphasis | HTML | PDF |
| --- | --- | --- | :---: |
| General | Security × AI overview | [resume.en.html](./resume.en.html) | [PDF](./Resume%20Qian%20Jiahong.pdf) |
| AI Security / Agent Security | Agent runtime boundaries, SAST+LLM cascade, vuln management | [agent-security](./directions/agent-security/resume.html) | [PDF](./directions/agent-security/resume.pdf) |
| Embodied AI / Realtime Multimodal Agents | Speech pipeline, multi-agent orchestration, Isaac Lab | [embodied-ai](./directions/embodied-ai/resume.html) | [PDF](./directions/embodied-ai/resume.pdf) |
| AI Infra | Quantization, operator numerics, vLLM serving | [ai-infra](./directions/ai-infra/resume.html) | [PDF](./directions/ai-infra/resume.pdf) |

<sub>Layout, factual baseline and how to add a new track: [directions/README.md](./directions/README.md).</sub>

<a id="upstream"></a>

## 🔓 Upstream Contributions

Changing code in someone else's repository is harder than stacking features in your own: you read the surrounding context, respect the style, and survive review. All of the below are merged on main.

| Upstream | PRs | What layer was touched |
| --- | :---: | --- |
| [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | 15 | Realtime voice agent framework: ASR post-processing, flow events and await semantics, optional dependency boundaries |
| [vllm-project/llm-compressor](https://github.com/vllm-project/llm-compressor) | 11 | Quantization recipes, MoE router score-function inference, config and encoding robustness |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | 8 | Multi-agent orchestration exports, observability hooks, CLI entry consistency |
| [intel/neural-compressor](https://github.com/intel/neural-compressor) | 5 | Auto-tune relative-loss baseline, file IO resource handling |
| [huggingface/peft](https://github.com/huggingface/peft) | 3 | LoRA delta-weight dead code, dtype consistency at merge |
| [pytorch/torchtitan](https://github.com/pytorch/torchtitan) | 3 | Training-script static-check baseline, unused globals |

<p align="center">
  <a href="./PR/README.md"><img src="https://img.shields.io/badge/📊_all_PR_records-534_merged-10B981?style=for-the-badge&logo=github&logoColor=white" alt="PR records" /></a>
</p>

<sub>Also merged in trivy, zaproxy, bearer, DefectDojo, checksec, NVIDIA TransformerEngine, oneDNN, OpenVINO, Isaac Lab, LlamaFactory and ms-swift — every entry is a clickable PR link.</sub>

<a id="projects"></a>

## 📌 Projects

| Project | What it does |
| --- | --- |
| **[HOS-LS](https://github.com/lxcxjxhx/HOS-LS)** | AI-driven code security analysis and attack-chain reasoning: rule pre-filter → multi-agent semantic review → AST evidence anchoring; submitted to the company's delivery tool platform |
| **[HOS_SKILL_WORKFLOW](https://github.com/lxcxjxhx/HOS_SKILL_WORKFLOW)** | Prompt factory for HOS workflows: LLM task orchestration, prompt assets, rerunnable workflow templates |

| Other repos | Notes |
| --- | --- |
| [HOS-MATCH-PROJECT](https://github.com/lxcxjxhx/HOS-MATCH-PROJECT) | Intel AI competition · Qwen2.5 + knowledge graph threat detection and visualization |
| [BOS-FS](https://github.com/lxcxjxhx/BOS-FS) | Frontend toolchain and component playground |
| [BOS-NI](https://github.com/lxcxjxhx/BOS-NI) | Security-operations documentation knowledge base (from the NSFOCUS internship) |
| [HOS-Qian-jia-hong-resume](https://github.com/lxcxjxhx/HOS-Qian-jia-hong-resume) | This repo · resume and achievement archive, README regenerated by Actions |

<a id="stack"></a>

## 🧰 Tech Stack

| Layer | What I use |
| --- | --- |
| Languages | Python (primary) · C / C++ (reading patches, touching operators) · TypeScript · Go / Java (upstream fixes) |
| AI / LLM | PyTorch · vLLM · PEFT / LoRA · llm-compressor · OpenVINO · MCP · RAG · multi-agent orchestration |
| Security | Nmap · Burp Suite · IDA / radare2 · Frida · Semgrep rules · WAF policy · MLPS compliance |
| Engineering | Docker · GitHub Actions · FastAPI · React / Taro · uv · CUDA / WSL2 troubleshooting |

<a id="writing"></a>

## ✍️ Writing

CSDN **Security Hyacinth** — the seam between AI and security, written so it can be reproduced.

| Original posts | Views | Likes | Followers | Bookmarks | Comments | Code snippets |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1,467** | 1.2M | 20K+ | 3,312 | 19,544 | 347 | 977 |

| Column | Posts | Kind |
| --- | :---: | --- |
| HOS-CTF \\| From Beginner to Nationals 2026 | 20 | 🔒 Paid |
| vLLM in Production: LLM Inference Engine in Practice (2026) | 70 | 🏭 Production |
| MCP in Practice: Building Controllable AI Tools and Agents | 69 | 📐 Systematic |
| HOS-AI \\| LLM Systems Engineering × Monetization | 150 | ⭐ Core |
| Daily Learning · HF/MS Model Evolution Log | 45 | 🔄 Ongoing |
| 77 Technical Thought Experiments: AI × Security | 76 | 💡 Creative |
| L's AI × Security Reasoning: 76 Defense and Attribution Cases | 76 | 💡 Creative |
| HOS Engineering First-Aid: Git · Python · AI Environment Lookup | 41 | 🔧 Reference |
| Professional Help Docs: Ready-to-use Templates | 40 | 📋 Templates |
| 2025 LLM + AIGC | 165 | 📦 Archive |
| 2025 CTF Full Question-Type & Writeup Collection | 160 | 📦 Archive |
| Personal Reflections (Security Hyacinth selection) | 13 | 💎 Selected |

<p align="center">
  <a href="https://security-hyacinth.blog.csdn.net/"><img src="https://img.shields.io/badge/→_Read_on_CSDN-FC5531?style=for-the-badge&logo=c&logoColor=white" alt="CSDN Blog" /></a>
</p>

<a id="honors"></a>

## 🏆 Honors & Certifications

- 🥇 **Competitions** — **First Prize** at the China-US Young Maker Competition, Intel AI competition, multiple national and provincial innovation awards
- 📜 **Certifications** — Alibaba Cloud Expert Blogger · Huawei Cloud Expert Blogger · Tencent Cloud Creator Star · Intel AI series · Ctrip tech series · CET-4 / CET-6 · Cybersecurity Incident Response (intermediate)
- ✍️ **Writing** — 1,467 original CSDN posts across 12+ structured columns on AI × Security
- 🔓 **Open source** — 7 PyPI packages · 3900 GitHub contributions this year · fine-tuned models on Hugging Face

**Current focus**

| Area | What I actually do |
| --- | --- |
| 🧠 LLM Apps | Qwen2.5 / LLaMA fine-tuning and local deployment, multi-agent systems, prompt engineering, vLLM serving, MCP |
| 🛡️ Cybersecurity | National-level CTF, automated red-team tooling, AI-driven code security analysis, attack-chain reasoning |
| ⚙️ AI Infra | Quantization and distillation, operator numerics, inference tuning, CUDA / WSL2 environment work |
| 🌐 Full-Stack | React + Taro frontends, FastAPI backends, small and mid-size web apps and mini programs |
| 🏥 Healthcare AI | Conversational and voice interfaces from a non-clinical angle |

<a id="contact"></a>

## 📬 Contact

| City | Shanghai, China | Phone | +86 199 2105 7118 |
| --- | --- | --- | --- |
| Email | [aqfxz_zh@qq.com](mailto:aqfxz_zh@qq.com) | Resumes | [中文](./简历%20钱佳宏.pdf) · [English](./Resume%20Qian%20Jiahong.pdf) |
| GitHub | [lxcxjxhx](https://github.com/lxcxjxhx) | CSDN | [Security Hyacinth](https://security-hyacinth.blog.csdn.net/) |
| PyPI | [security_hyacinth](https://pypi.org/user/security_hyacinth/) | Hugging Face | [lxcxjxhx](https://huggingface.co/lxcxjxhx) |

<p align="center">
  <a href="https://github.com/lxcxjxhx"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://security-hyacinth.blog.csdn.net/"><img src="https://img.shields.io/badge/CSDN-FC5531?style=for-the-badge&logo=c&logoColor=white" alt="CSDN" /></a>
  <a href="https://pypi.org/user/security_hyacinth/"><img src="https://img.shields.io/badge/PyPI-3775A9?style=for-the-badge&logo=pypi&logoColor=white" alt="PyPI" /></a>
  <a href="https://huggingface.co/lxcxjxhx"><img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face" /></a>
</p>

---

<p align="center">
  <sub>README generated by GitHub Actions · 最后更新 2026-12-09</sub><br/>
  <img src="https://komarev.com/ghpvc/?username=lxcxjxhx&style=flat-square&color=0A84FF" alt="Profile Views" />
</p>
