# Output Template

Use this structure unless the user asks for another format. The output should read like a rigorous Chinese mathematical commentary rather than a general summary.

## Required Deliverables

Create one new output folder in the same directory as the source PDF. Keep at least these files together:

```text
<pdf-parent>/<pdf-stem>-derivation-output/
  report.tex
  report.pdf
  report.md
  report.aux
  report.log
  report.out
  report.fls
  report.fdb_latexmk
  ...
```

- `report.tex` is the source of truth for the PDF.
- `report.pdf` must be rendered from `report.tex`, not exported from another editor.
- `report.pdf` should use an IEEE-like double-column layout by default.
- `report.md` must match the same mathematical content and use standard LaTeX math syntax.
- Keep LaTeX auxiliary files unless the user explicitly asks to clean them.

## Required Top-Level Structure

```markdown
# <论文标题中文>

## 1. 文献信息
- 第一作者：
- 所属机构（中文）：
- 期刊：
- 摘要：

## 2. 论文试图解决的数学问题

## 3. 全文数学推导逐段详解
### 3.1 <推导块标题>
- 推导目标：
- 已知条件：
- 原文关键公式：
- 详细推导：
- 每一步为什么成立：
- 原文省略了什么：
- 与后文关系：

## 4. 创新点对应的数学推导重建
### 4.1 <创新点标题>
- 原文中的创新表述：
- 对应数学承载体：
- 从头重新推导：
- 难点是什么：
- 易错点：
- 这一创新到底新增了什么：

## 5. 仍需外部结果或无法闭合之处（如有）
```

## Section Rules

### Section 1

- `第一作者` must follow author order.
- `所属机构（中文）` must refer to the first author only.
- `摘要` should briefly state what system or problem class is studied, what main method is constructed, and what guarantee, closure property, or main result the paper achieves.
- The Chinese paper title should appear as the document title, not as a repeated bullet inside `文献信息`.

### Section 2

- State the mathematical problem in the paper's own terms.
- Introduce only the symbols needed for later derivations.
- Explain the objective, governing equations, constraints, or target theorem before entering the proof chain.

### Section 3

- Order derivation blocks by logical dependency, not by what seems most important.
- Create as many subsections as needed to avoid skipping mathematics.
- If a proof spans the main text and appendix, treat it as one chain and say where the appendix continues it.
- When the paper repeats a formula later but now uses it critically, explain the new role instead of copying the old explanation verbatim.

### Section 4

- This section is mandatory whenever the paper contains a mathematical innovation.
- Re-derive the innovation from scratch even if Section 3 already explained the original proof flow.
- Focus on why the innovation is mathematically nontrivial, not only why it is useful.

### Section 5

- Use this section when the paper relies on an external theorem, background lemma, or unstated regularity condition that is necessary to justify a step.
- Be explicit about the boundary between what the PDF proves and what would require outside material.

## Style Rules

- Write in Chinese.
- Use formal, technical prose.
- If a specialized English term is uncommon in Chinese, keep the English original in parentheses on first appearance and in the relevant subsection title.
- If a specialized term should retain its English stem, keep that stem directly in headings and body text. For example, write `约束 Zonotope`, not any phonetic Chinese transliteration of `Zonotope`.
- If a heading or title already contains a stable mixed Chinese-English term such as `约束 Zonotope`, do not append an extra English gloss in parentheses.
- Keep formulas in LaTeX.
- In Markdown, use `$...$` for inline math and `$$...$$` for display math.
- Prefer short paragraphs with precise transitions.
- Avoid vague comments such as `这里经过一些变换即可得到`.
- Avoid colloquial descriptions such as `昂贵`, `便宜`, `麻烦`, `简单粗暴`, or similar non-academic evaluations.
- If a derivation is reconstructed rather than explicitly shown in the paper, label it as `根据上下文补全`.
- When citing an original numbered equation, show the equation itself instead of only its number.
- In `report.md`, mark original equation identifiers as red HTML spans such as `<span style="color:red">Eq. (13)</span>`.
- Render every `难点` and `易错点` entry in purple. In Markdown, use purple HTML styling for these entries; in TeX, use a dedicated purple macro.
- Do not add a standalone `位置` field. Use Eq identifiers, theorem names, or proposition names as anchors instead.

## TeX Mapping Rules

- Use the same top-level section order in `report.tex` and `report.md`.
- Prefer an IEEE-like double-column class such as `IEEEtran` together with XeLaTeX-compatible Chinese support when rendering the PDF.
- In double-column mode, rewrite long display equations with `aligned`, `split`, or equivalent multi-line math environments when needed to avoid column overflow.
- Keep formulas as standard LaTeX math in both files; do not rewrite formulas into Unicode pseudo-math.
- Do not allow the PDF version to contain derivation steps that are missing from `report.md`, or vice versa.
- In `report.tex`, load a color package and render original paper equation identifiers in red, for example `\textcolor{red}{Eq. (13)}`.
- In `report.tex`, define dedicated purple macros for `难点` and `易错点`, and apply them consistently wherever those blocks appear.
