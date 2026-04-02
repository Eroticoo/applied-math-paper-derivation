# Derivation Playbook

Use this reference when the paper contains dense proofs, omitted algebra, functional-analysis steps, matrix inequalities, convergence arguments, or innovation-heavy derivations that need to be reconstructed carefully.

## Core Rule

Do not describe a derivation as a black box. For each nontrivial transition, answer three questions:

1. What is being transformed
2. Why the transformation is valid
3. What difficulty the transformation resolves

## Step Template For Any Derivation

For each derivation block, explain in this order:

1. `目标`
State exactly which formula, inequality, estimate, existence claim, or update rule is being obtained.

2. `已知条件`
List the prior equations, assumptions, theorem statements, definitions, regularity conditions, or background tools used in this block.

3. `原文起点`
Quote or restate the minimum source formulas needed to begin.

4. `原文公式展示`
Show the original formula block explicitly before explaining it. If the paper gives equation numbers, display the equation together with a red citation marker such as `\textcolor{red}{Eq. (13)}` in TeX or `<span style="color:red">Eq. (13)</span>` in Markdown.

5. `逐步推导`
Expand the transition line by line. Do not jump from the first line to the last line in one paragraph.

6. `每一步为何成立`
For each line transition, name the justification: substitution, rearrangement, boundedness, positivity, Hölder inequality, Young inequality, Cauchy-Schwarz, convexity, spectral decomposition, Taylor expansion, dominated convergence, integration by parts, Gronwall inequality, compact embedding, and so on.

7. `原文省略了什么`
State which intermediate manipulations, estimate closures, or hidden assumptions are not written explicitly in the paper.

8. `本步的数学作用`
Explain whether the block establishes feasibility, boundedness, stability, convergence, identifiability, optimality, existence, uniqueness, rate estimate, or algorithmic correctness.

## Language Discipline

- Use academic Chinese rather than spoken or evaluative phrasing.
- Avoid informal wording such as `昂贵`, `便宜`, `麻烦`, `简单粗暴`, `很厉害`, or similar.
- When a Chinese translation of a specialized term is uncommon or unstable, keep the English original in parentheses on first appearance and in the relevant subsection title.
- If the specialized term has a canonical English stem that should remain visible, preserve that stem directly. For example, use `Zonotope` rather than any phonetic Chinese transliteration.

## Common Derivation Families

### Algebraic And Operator Rearrangement

Use this pattern when the paper moves between equivalent equations, operator forms, or transformed variables.

- Track every substitution and variable rename.
- Check whether inverse operators, determinants, or resolvents require non-singularity.
- If the paper compresses several matrix manipulations into one line, separate them.

### Differential, Integral, And Variational Steps

Use this pattern for ODE, PDE, calculus of variations, weak formulations, and energy estimates.

- State differentiability or integrability assumptions before differentiating or integrating.
- When integrating by parts, show the boundary term and say why it vanishes or remains.
- When the argument switches from strong form to weak form, explain the test space and admissible functions.

### Matrix Inequalities And Stability Proofs

Use this pattern for Lyapunov analysis, LMIs, spectral bounds, and quadratic forms.

- Check matrix dimensions and symmetry assumptions.
- State when positive definiteness, semidefiniteness, or Schur complement conditions are required.
- If a bound is conservative, say where the conservatism enters.

### Optimization, Duality, And KKT Arguments

Use this pattern for optimality systems, proximal updates, constrained problems, and convex analysis.

- Separate primal feasibility, dual feasibility, stationarity, and complementary slackness.
- Distinguish convex cases from nonconvex cases; do not borrow convex conclusions without saying so.
- When a proximal or gradient update is derived, show the objective component that produces it.

### Stochastic And Probabilistic Arguments

Use this pattern for expectation bounds, martingale steps, concentration, or stochastic convergence.

- State the sigma-field, independence, adaptedness, or conditional expectation facts needed.
- Distinguish almost sure, in probability, in mean square, and in distribution conclusions.
- When exchanging limit and expectation, name the supporting theorem or condition.

### Functional Analysis And Existence Arguments

Use this pattern for compactness, weak convergence, fixed-point, monotonicity, semigroup, or Sobolev arguments.

- State the function space before using norm estimates.
- Specify whether convergence is strong, weak, weak-star, or compact.
- Explain where coercivity, continuity, monotonicity, or compactness enters.

## Innovation Re-Derivation Protocol

For each mathematical innovation, follow this stricter protocol:

1. `锁定创新承载体`
Find the exact theorem, lemma, proposition, estimate, decomposition, or update rule that carries the novelty.

2. `切出最小公式链`
Keep only the equations and assumptions needed to rebuild that novelty. Exclude broad narrative text.

3. `从前置结果重新出发`
Restart from previously established formulas or clearly cited background results. Do not rely on the paper's compressed jump if you can derive it explicitly.

4. `独立完成推导`
Write the derivation as if teaching a graduate student who has the prerequisites but has not seen the paper.

5. `定位难点`
Name the real obstruction:
- nonlinear coupling cannot close directly
- singular term needs regularization
- an estimate needs the right auxiliary functional
- constants must be chosen to absorb cross terms
- weak convergence is not enough and compactness is needed
- operator inversion needs coercivity or spectral gap
- stochastic dependence breaks naive factorization

6. `给出易错点`
State the step where a reader is most likely to misuse an inequality, forget a condition, or lose a sign or factor.

- When drafting the final report, render `难点` and `易错点` as visually distinct alert blocks; in the PDF version, use purple text consistently.

## What Counts As “Do Not Skip”

Do not skip any step that would force a mathematically trained reader to pause and fill in missing work. In practice, this includes:

- any change of variables
- any norm or inequality estimate
- any elimination of a cross term
- any conclusion that a sequence is bounded or convergent
- any appeal to a named theorem without restating the local role it plays
- any appendix proof that supports a main theorem
- any phrase like `straightforward`, `obvious`, `standard`, `similarly`, or `after some calculations`
