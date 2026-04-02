---
name: applied-math-paper-derivation
description: Read a local English applied-mathematics paper PDF and produce a Chinese, derivation-first report package saved in a new sibling folder next to the source PDF. Use when Codex must extract the first author's name, institution in Chinese, journal, and paper title in Chinese, add a concise abstract-style summary of what the paper achieves, write a LaTeX report in IEEE-like double-column format, render it to PDF while keeping the .tex and auxiliary build files, write a matching Markdown report with standard LaTeX math syntax, and explain every mathematical derivation or innovation re-derivation in strict logical order.
---

# Applied Math Paper Derivation

## Goal

Turn an English applied-mathematics PDF into a Chinese mathematical report package that stays focused on derivations rather than generic summary. Treat the paper as a chain of claims, formulas, and proof steps that must be reconstructed with strict logical order, then delivered as synchronized `report.tex`, `report.pdf`, and `report.md`.

## Output Contract

- Create one dedicated output folder in the same directory as the source PDF before drafting any report files.
- Use `python3 scripts/init_output_folder.py "<pdf-path>"` to create the folder unless the user already gave a target folder.
- The output folder must keep these deliverables together:
  - `report.tex`
  - `report.pdf`
  - `report.md`
  - LaTeX auxiliary files created during compilation such as `.aux`, `.log`, `.out`, `.fls`, `.fdb_latexmk`, `.toc`, or similar
- Do not delete the `.tex` source or LaTeX build artifacts after the PDF is generated unless the user explicitly asks for cleanup.
- Fill these four fields in `文献信息`:
  - `第一作者`
  - `所属机构（中文）`
  - `期刊`
  - `摘要`
- Use the document title itself for `论文标题（中文）`; do not repeat `论文标题（中文）`, `原文标题`, or `事实状态` inside `文献信息`.
- When a technical term is uncommon in Chinese or the translation may be ambiguous, keep the English original on first appearance and in relevant headings using the form `中文（English）`.
- For canonical object names that the user wants preserved in English, keep the English token itself throughout the report. For example, write `Zonotope`, `constrained Zonotope`, or `Taylor Zonotope`, and never replace `Zonotope` with a phonetic Chinese transliteration.
- Keep the explanation source-grounded. Explicitly distinguish:
  - `原文直接可证实` for facts that appear in the PDF
  - `根据上下文补全` for steps or interpretations that you reconstruct
- Write `report.tex` first, then compile it into `report.pdf`, then write `report.md` so the two reports stay aligned.
- Render `report.pdf` in an IEEE-like double-column layout by default unless the user explicitly asks for another page style.
- Keep formulas in both `report.tex` and `report.md` as standard LaTeX math rather than rasterized prose.
- In `report.md`, use `$...$` for inline math and `$$...$$` for display math.
- Use formal academic Chinese throughout. Avoid colloquial or value-judgment wording such as `昂贵`, `便宜`, `简单粗暴`, `好很多`, or similar informal descriptions of formulas, proofs, or algorithms.
- When discussing an original proof, theorem, lemma, proposition, or equation chain, do not cite only the Eq number. Reproduce the original formula or the minimum original formula block first, then explain it.
- In `report.tex`, mark original paper equation references in red, for example `\textcolor{red}{Eq. (13)}`. In `report.md`, mark them as red HTML spans such as `<span style="color:red">Eq. (13)</span>`.
- In `report.tex`, render every `难点` and `易错点` entry in purple. In `report.md`, mirror the same emphasis with purple HTML styling when these entries are present.
- Cover every place where mathematics is actually developed: body sections, theorem or lemma blocks, proofs, appendices, algorithm-update formulas, inequality chains, convergence arguments, error estimates, asymptotic steps, and any sentence that jumps with phrases such as `it follows`, `after some algebra`, `by standard arguments`, or `similarly`.
- Do not skip a derivation merely because the paper calls it straightforward. Expand hidden steps.
- If a derivation cannot be closed from the PDF alone, state exactly which assumption, cited theorem, or missing background result blocks closure.

## Workflow

1. Create the output folder first
- Run `python3 scripts/init_output_folder.py "<pdf-path>"`.
- By default, the script creates a new sibling folder next to the source PDF and seeds `report.tex` plus `report.md`.
- Keep all generated report files inside that folder.

2. Read the PDF end to end
- Do not work from the abstract alone.
- Identify the title, author list, affiliations, journal line, section structure, theorem-like blocks, appendix sections, and numbered equations.
- Build a derivation inventory before drafting the final explanation.

3. Extract bibliographic metadata first
- Identify the first author by author order, not by the corresponding-author marker.
- Translate the first author's institution into standard Chinese. If the translation is uncertain, give the Chinese rendering first and retain the original English in parentheses.
- Determine the journal from the PDF header, footer, cover page, or citation metadata. Prefer the actual venue name over the publisher imprint.
- Translate the paper title into normal academic Chinese. Do not write an advertising-style paraphrase.
- Use the translated Chinese title as the document title rather than repeating it inside `文献信息`.
- Write a concise `摘要` under `文献信息` that states what model class is studied, what method is proposed, and what guarantee or closure property the paper achieves.
- If the paper title or later section headings contain uncommon specialized terms, keep the English original in parentheses after the Chinese term.
- If a specialized term is better preserved as an English stem, keep that stem directly in the Chinese title or heading. For example, prefer `约束 Zonotope` over any phonetic transliteration of `Zonotope`.
- When the heading or title already contains a stable mixed Chinese-English term such as `约束 Zonotope`, do not append an extra English gloss in parentheses.

4. Inventory every mathematical derivation
- Treat a passage as a derivation whenever one formula, inequality, bound, update rule, or conclusion depends on previous mathematical content.
- Include: model setup to objective derivations, discretization steps, normalization, theorem proofs, lemma proofs, operator manipulations, matrix identities, integral transforms, optimization conditions, error recursions, existence or uniqueness arguments, convergence rates, and appendix-only proofs.
- Ignore only pure definitions or exact repetitions with no new mathematical movement.
- Load [derivation-playbook.md](./references/derivation-playbook.md) before expanding dense proof blocks or innovation derivations.

5. Draft `report.tex` in strict dependency order
- When the paper jumps steps, reconstruct the missing intermediate algebra or analysis explicitly.
- State the role of each step: substitution, expansion, factorization, norm bound, Taylor expansion, integration by parts, matrix inequality, change of variables, KKT condition, fixed-point argument, Lyapunov construction, Gronwall estimate, compactness argument, and so on.
- State where each assumption enters. Do not say an assumption is used "somewhere later"; tie it to a specific step.
- Check dimensions, domains, and symbol consistency when matrices, operators, or function spaces appear.
- If a step is valid only under hidden regularity, positivity, convexity, boundedness, or invertibility conditions, surface that dependence explicitly.
- Load [output-template.md](./references/output-template.md) and use the same section order in `report.tex` and `report.md`.
- Keep `report.tex` as the PDF source of truth. Do not compile from an ad hoc temporary file outside the output folder.
- Use an IEEE-like double-column template for `report.tex`. Prefer `IEEEtran` with XeLaTeX-compatible Chinese support when the local environment can compile it.
- In double-column mode, proactively split long display equations with `aligned`, `split`, or equivalent structures so formulas fit the column width instead of overflowing.
- Define reusable TeX macros for purple `难点` and `易错点` blocks and use them consistently rather than hand-coloring each line ad hoc.
- When a subsection analyzes original equations, show the original formulas explicitly before interpretation. Do not write only `see Eq. (k)`.
- In proof-oriented subsections, pair each cited original result with the concrete displayed formula block that the subsequent explanation depends on.

6. Re-derive the innovation mathematics separately
- Identify the mathematics that actually carries the innovation, not only the wording in the introduction.
- For each innovation claim, isolate the minimal formula chain, theorem chain, or construction that supports it.
- Re-derive that chain from earlier paper results or clearly cited background tools as if proving it again from scratch.
- After the re-derivation, explain why the step is hard: nonlinear coupling, singular terms, operator inversion, estimate closure, delicate constant choice, weak compactness, stochastic dependence, or another genuine mathematical obstacle.
- State whether the novelty lies in a new model, a new decomposition, a new inequality, a new existence argument, a sharper bound, a new convergence mechanism, or a new update rule.

7. Compile `report.pdf`
- Run `bash scripts/build_report_pdf.sh "<output-dir>"` after the LaTeX draft is complete.
- Keep compilation outputs in the same output folder as `report.tex`.
- If compilation fails, fix the TeX source and rerun. Do not hand off only `report.tex` when the environment can build the PDF.

8. Write `report.md` from the finalized LaTeX content
- Mirror the final section structure and mathematical content from `report.tex`.
- Preserve standard LaTeX syntax for all formulas in Markdown.
- Keep the main body centered on derivations rather than background exposition.
- Use equation identifiers, theorem names, proposition names, or corollary names so the user can map explanations back to the paper.
- Preserve the same bilingual uncommon terms and the same original-formula displays used in `report.tex`.
- When citing original equations in Markdown, use red HTML spans for the Eq identifiers and place the actual formulas directly below them.
- Do not add a standalone `位置` field in the report structure. Equation identifiers and theorem labels are the primary anchors.

9. Run a final completeness pass
- Confirm that every theorem, lemma, proposition, corollary, remark, and appendix proof used in the paper's logic has been either explained or explicitly ruled out as non-derivational.
- Confirm that every later-cited equation has already been explained when it first becomes mathematically important.
- Confirm that `文献信息` contains `第一作者`、`所属机构（中文）`、`期刊`、`摘要`, and that the document title carries the Chinese paper title.
- Confirm that every innovation point has a separate re-derivation plus a difficulty diagnosis.
- Confirm that `report.tex`, `report.pdf`, and `report.md` exist in the same output folder.
- Confirm that the Markdown and PDF content do not drift in headings, notation, or formulas.

## Failure Handling

- If the PDF text layer is weak, use OCR or page rendering if available, but keep all claims tied to visible source content.
- If the journal cannot be identified confidently, say so and list the competing possibilities rather than guessing.
- If the first author has multiple affiliations, map only the affiliations explicitly attached to that author.
- If a proof depends on an external cited theorem that is not reproduced in the PDF, explain the dependency boundary and summarize only what is strictly needed to understand the local step.
- If the paper is partly outside applied mathematics but still contains substantial formal derivation, continue and keep the focus on the mathematical core.
- If `latexmk` or `xelatex` is unavailable, keep `report.tex` in the output folder, explain the environment blocker precisely, and state that `report.pdf` could not be rendered locally.

## Typical Requests

- `Use $applied-math-paper-derivation to read this English PDF, create a sibling output folder, and produce report.tex, report.pdf, and report.md.`
- `Use $applied-math-paper-derivation to tell me the first author, Chinese institution, journal, Chinese title, and then unpack the proof logic section by section in both LaTeX and Markdown.`
- `Use $applied-math-paper-derivation to find the real innovation math in this paper, re-derive it, explain why it is difficult, and render the final report to PDF.`
- `Use $applied-math-paper-derivation to read this appendix-heavy applied-math paper and do not skip any omitted algebraic step; keep the .tex and compile artifacts.`

## Resources

- `scripts/init_output_folder.py`: Create a sibling output folder next to the source PDF and seed `report.tex` plus `report.md`.
- `scripts/build_report_pdf.sh`: Compile `report.tex` into `report.pdf` while keeping LaTeX auxiliary files.
- [derivation-playbook.md](./references/derivation-playbook.md): Detailed checklist for expanding every proof step and re-deriving innovation mathematics.
- [output-template.md](./references/output-template.md): Required output folder layout, Markdown structure, and LaTeX section mapping.
