# 多方向简历目录

模型能力上得快，一个方向撑不住求职面。这里按**方向**分版本维护简历：事实口径只有一份（GitHub 已合并 PR 记录），每个方向只换叙事重心与证据挑选。

```
directions/
├─ README.md                  ← 本文件：结构、口径、维护流程
├─ assets/
│  ├─ resume.css              ← 三个方向版共用的样式（改动即三份同步生效）
│  └─ photo.jpg               ← 证件照（原 resume.html 内置 base64 抽出）
├─ agent-security/
│  ├─ resume.html             ← AI 安全 / 智能体安全
│  └─ resume.pdf              ← 一页 A4，直接投
├─ embodied-ai/
│  ├─ resume.html             ← 具身智能 / 实时多模态 Agent
│  └─ resume.pdf
└─ ai-infra/
   ├─ resume.html             ← AI Infra / 大模型训推基础设施
   └─ resume.pdf
```

仓库根目录的 `resume.html` / `resume.en.html` 是**通用版**，不挑方向时用；三个方向版各自一页。

## 三个方向各自押什么

| 方向 | 一句话定位 | 主打证据（上游合并 PR） | 事实来源 |
| --- | --- | --- | --- |
| AI 安全 / 智能体安全 | 会写扫描器、懂 Agent 运行时边界的安全工程师 | pentestagent #86/#82、strix #1690、trivy #11013、bearer #2007、DefectDojo #15391/#15430、zaproxy #9411、checksec #349、SkillEvaluator #447、inspect_ai #6409 | 自建 HOS-LS（SAST+LLM 级联）、绿盟交付/等保 |
| 具身智能 / 实时多模态 | 能把 ASR→LLM→TTS 实时链路跑通并改上游的人 | pipecat 15 条（#6575 语音幻觉、#6621 await 语义、#6609 可选依赖、#6690 预算、#6759 编码）、agent-framework 8 条、IsaacLab #8924、FoldMobileGym #1、openvino #36859 | 智医语伴机器人（Intel AI PC）、本地语音管道 |
| AI Infra | 能在量化 / 算子 / 推理服务交界处定位缺陷的人 | TransformerEngine #3891、llm-compressor #3557/#3572/#3486、peft #3396、neural-compressor #2652、torchtitan #5773、oneDNN #6432、compressed-tensors #1038 | HOS-Model-Optimizer、vLLM 专栏 70 篇 |

## 事实口径（三版共用，改数字时一起改）

- 已合并 PR 总数 **539**（含自建项目），第三方上游 **101 条 / 43 仓**。
- 数字来自 `gh search prs --author=lxcxjxhx --merged --limit 1000`，重新统计前先跑一遍，别手改。
- 每条 PR 都带可点链接；不写「参与」「负责」这类无法验证的措辞，写「改了什么、为什么、后果是什么」。

## 维护流程

1. **换方向投递**：直接取 `directions/<方向>/resume.pdf`，文件名不用改。
2. **内容更新**：只改 `resume.html`，然后重出 PDF：
   ```bash
   # Windows / Git Bash，需 Edge 或 Chrome
   "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new \
     --disable-gpu --no-pdf-header-footer \
     --print-to-pdf="$(pwd)/directions/ai-infra/resume.pdf" \
     "file:///$(pwd)/directions/ai-infra/resume.html"
   ```
   打印前先确认 `resume.pdf` 的 `Page` 数为 1（多想一行字就会掉到第二页）：
   ```bash
   python -c "import re;print(len(re.findall(rb'/Type\s*/Page[^s]',open('directions/ai-infra/resume.pdf','rb').read())))"
   ```
3. **加一个新方向**：
   ```bash
   mkdir directions/<new-direction>
   cp directions/ai-infra/resume.html directions/<new-direction>/resume.html
   # 改 target 行、方向匹配亮点、开源贡献清单、项目排序，其余（头部 / 技能 / 证书）复用
   ```
   然后把新目录补进本文件表格和两份根 README 的 Resume Center 表。
4. **样式统一改**：只动 `assets/resume.css`，三份一起变；不要再往单个 HTML 里塞 `<style>`。

## 排版约束（吃过亏的地方）

- 一页是硬约束：正文 9pt / 行高 1.34、`.pr-list` 8.6pt，screen 高度超过约 1000px 就会在打印时分页（浏览器打印比屏幕再高约 10%）。
- 正文用 `../assets/resume.css` 相对路径，三份共用；照片同理，别再嵌 base64。
- 打印边距由 `body { padding: 8mm 14mm 6mm 14mm }` 控制，`@page { size: A4; margin: 0 }` 必须保留。
