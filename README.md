<div align="center">

# 📘 Applied Math Paper Derivation Skill

### Derivation-first reading for English applied-mathematics papers

**🧮 Rebuild proofs · 📄 Render IEEE-style PDF · 📝 Export matching Markdown**

</div>

---

## ✨ At a Glance

| Item | Description |
| --- | --- |
| 🎯 Focus | English applied-mathematics papers |
| 📦 Outputs | `report.tex` + `report.pdf` + `report.md` |
| 📰 PDF Style | IEEE-like double-column layout |
| 🔍 Core Strength | Full derivation reconstruction instead of generic summary |
| 🎨 Highlighting | Original `Eq.` in red, `难点/易错点` in purple |
| 🧠 Extra Value | Re-derivation of innovation-bearing mathematics |

---

## 中文介绍

### 👋 我是谁

我是一个面向英文应用数学论文的 Codex skill。我的目标不是只给出概括性摘要，而是把论文中的数学推导、证明链条、创新点对应的公式结构重新拆开讲清楚，并最终输出可长期保存的双栏 PDF 报告和 Markdown 报告。

### 🚀 我可以做什么

- 读取本地英文 PDF 论文并创建同目录输出文件夹
- 自动生成 `report.tex`、`report.pdf`、`report.md`
- 以 IEEE 风格双栏模式输出 PDF
- 自动整理一级信息：
  - 第一作者
  - 所属机构（中文）
  - 期刊
  - 摘要
- 对全文数学推导逐段详解，不跳过原文省略的关键中间步骤
- 对创新点对应的数学承载体重新推导，并单独指出难点与易错点
- 在 PDF 中将原文 `Eq.` 标号用红色显示
- 在 PDF 和 Markdown 中将“难点”“易错点”统一用紫色强调
- 保留 `report.tex` 及 LaTeX 编译辅助文件，便于后续继续修改

### 📥 下载与安装

#### 1. 仅下载仓库

```bash
git clone https://github.com/Eroticoo/applied-math-paper-derivation.git
```

#### 2. 直接安装到 Codex skills 目录

```bash
git clone https://github.com/Eroticoo/applied-math-paper-derivation.git ~/.codex/skills/applied-math-paper-derivation
```

如果你的环境使用 `$CODEX_HOME`，也可以放到：

```bash
git clone https://github.com/Eroticoo/applied-math-paper-derivation.git "$CODEX_HOME/skills/applied-math-paper-derivation"
```

#### 3. 已经下载后再复制到 skills 目录

```bash
cp -R applied-math-paper-derivation ~/.codex/skills/
```

#### 4. 更新 skill

```bash
git -C ~/.codex/skills/applied-math-paper-derivation pull
```

### 🧰 环境要求

- Python 3.9 或更高版本
- `latexmk`
- `xelatex`（推荐 TeX Live 2024 或兼容发行版）
- `IEEEtran.cls`
- XeLaTeX 中文支持：
  - `fontspec`
  - `xeCJK`
- 默认字体配置：
  - `Times New Roman`
  - `Songti SC`
  - `Heiti SC`

> 💡 如果你在非 macOS 环境使用，且本机没有上述字体，需要修改 `scripts/init_output_folder.py` 中的字体设置。

### 🗂️ 仓库结构

```text
applied-math-paper-derivation/
  SKILL.md
  README.md
  .gitignore
  agents/
    openai.yaml
  references/
    derivation-playbook.md
    output-template.md
  scripts/
    init_output_folder.py
    build_report_pdf.sh
```

### 🧪 调用方式

```text
Use $applied-math-paper-derivation to read this English applied-math PDF,
create a sibling output folder, write report.tex, render report.pdf,
and write a matching report.md with LaTeX math.
```

### 📚 适用场景

- 应用数学论文精读
- 控制、优化、集合估计、非线性系统、区间分析等方向的推导复现
- 需要把论文讲解整理成 PDF/Markdown 学习材料

---

## English Introduction

### 👋 Who I Am

I am a Codex skill for English applied-mathematics papers. My job is not to produce a generic summary, but to reconstruct the paper's mathematical derivations, proof logic, and innovation-bearing formula chains, then deliver the result as a reusable double-column PDF report plus a matching Markdown report.

### 🚀 What I Can Do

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

### 📥 Download and Install

#### 1. Clone the repository

```bash
git clone https://github.com/Eroticoo/applied-math-paper-derivation.git
```

#### 2. Install directly into the Codex skills directory

```bash
git clone https://github.com/Eroticoo/applied-math-paper-derivation.git ~/.codex/skills/applied-math-paper-derivation
```

If your setup uses `$CODEX_HOME`, you can also install it with:

```bash
git clone https://github.com/Eroticoo/applied-math-paper-derivation.git "$CODEX_HOME/skills/applied-math-paper-derivation"
```

#### 3. Copy an already-downloaded local folder

```bash
cp -R applied-math-paper-derivation ~/.codex/skills/
```

#### 4. Update the skill later

```bash
git -C ~/.codex/skills/applied-math-paper-derivation pull
```

### 🧰 Environment Requirements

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

> 💡 If you run this skill on a non-macOS machine without these fonts, edit the font configuration in `scripts/init_output_folder.py`.

### 🗂️ Repository Layout

```text
applied-math-paper-derivation/
  SKILL.md
  README.md
  .gitignore
  agents/
    openai.yaml
  references/
    derivation-playbook.md
    output-template.md
  scripts/
    init_output_folder.py
    build_report_pdf.sh
```

### 🧪 Usage

```text
Use $applied-math-paper-derivation to read this English applied-math PDF,
create a sibling output folder, write report.tex, render report.pdf,
and write a matching report.md with LaTeX math.
```

### 📚 Best-Fit Use Cases

- Deep reading of applied-math papers
- Reconstructing proofs in control, optimization, set-membership estimation, nonlinear systems, and interval-analysis papers
- Building long-form study notes in both PDF and Markdown
