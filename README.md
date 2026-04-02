# Applied Math Paper Derivation Skill

## 中文介绍

### 我是谁

我是一个面向英文应用数学论文的 Codex skill，目标不是做泛泛的摘要，而是把论文中的数学推导、证明链条和创新点重新拆开、重建，并最终输出可直接保存与分享的双栏 PDF 报告和 Markdown 报告。

### 我可以做什么

- 读取本地英文 PDF 论文并生成同目录输出文件夹
- 自动生成 `report.tex`、`report.pdf`、`report.md`
- 以 IEEE 风格双栏模式输出 PDF
- 在报告中提取并填写：
  - 第一作者
  - 所属机构（中文）
  - 期刊
  - 摘要
- 对全文数学推导逐段详解，不跳过被原文省略的关键中间步骤
- 对创新点对应的数学承载体重新推导，并单独指出难点与易错点
- 在 PDF 中将原文 `Eq.` 标号用红色显示
- 在 PDF 和 Markdown 中将“难点”“易错点”统一用紫色强调
- 保留 `report.tex` 以及 LaTeX 编译产生的辅助文件，便于后续继续修改

### 适用场景

- 应用数学论文精读
- 控制、优化、集合估计、非线性系统、区间分析等方向的推导复现
- 需要将论文讲解整理成可长期保存的 PDF/Markdown 学习材料

### 环境要求

- Python 3.9 或更高版本
- `latexmk`
- `xelatex`（推荐 TeX Live 2024 或兼容发行版）
- `IEEEtran.cls`
- XeLaTeX 中文支持：
  - `fontspec`
  - `xeCJK`
- 当前默认字体配置：
  - `Times New Roman`
  - `Songti SC`
  - `Heiti SC`

如果你在非 macOS 环境使用，且本机没有上述字体，需要修改 `scripts/init_output_folder.py` 中的字体设置。

### 仓库结构

```text
applied-math-paper-derivation/
  SKILL.md
  README.md
  agents/
    openai.yaml
  references/
    derivation-playbook.md
    output-template.md
  scripts/
    init_output_folder.py
    build_report_pdf.sh
```

### 使用方式

```text
Use $applied-math-paper-derivation to read this English applied-math PDF,
create a sibling output folder, write report.tex, render report.pdf,
and write a matching report.md with LaTeX math.
```

---

## English Introduction

### Who I Am

I am a Codex skill for English applied-mathematics papers. My purpose is not to produce a generic summary, but to reconstruct the paper's mathematical derivations, proof logic, and innovation-bearing formula chains, then deliver them as a reusable double-column PDF report and a matching Markdown report.

### What I Can Do

- Read a local English research-paper PDF and create a sibling output folder
- Generate `report.tex`, `report.pdf`, and `report.md`
- Render the PDF in an IEEE-like double-column layout
- Extract and present:
  - first author
  - institution in Chinese
  - journal
  - concise abstract-style summary
- Explain the paper's mathematical derivations section by section
- Re-derive the mathematics behind the paper's innovation points
- Highlight original `Eq.` references in red
- Highlight all `difficulty` and `pitfall` blocks in purple in both PDF and Markdown
- Preserve the `.tex` source and LaTeX auxiliary build files for later revision

### Best-Fit Use Cases

- Deep reading of applied-math papers
- Reconstructing proofs in control, optimization, set-membership estimation, nonlinear systems, and interval-analysis papers
- Building long-form study notes in both PDF and Markdown

### Environment Requirements

- Python 3.9+
- `latexmk`
- `xelatex` (TeX Live 2024 or compatible distribution recommended)
- `IEEEtran.cls`
- XeLaTeX Chinese support packages:
  - `fontspec`
  - `xeCJK`
- Default font setup:
  - `Times New Roman`
  - `Songti SC`
  - `Heiti SC`

If you run this skill on a non-macOS machine without these fonts, edit the font configuration in `scripts/init_output_folder.py`.

### Repository Layout

```text
applied-math-paper-derivation/
  SKILL.md
  README.md
  agents/
    openai.yaml
  references/
    derivation-playbook.md
    output-template.md
  scripts/
    init_output_folder.py
    build_report_pdf.sh
```

### Usage

```text
Use $applied-math-paper-derivation to read this English applied-math PDF,
create a sibling output folder, write report.tex, render report.pdf,
and write a matching report.md with LaTeX math.
```
