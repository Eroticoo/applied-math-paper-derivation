#!/usr/bin/env python3

import argparse
import re
from pathlib import Path


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    return text or "paper"


MD_TEMPLATE = """# 论文标题中文待补充

## 1. 文献信息
- 第一作者：
- 所属机构（中文）：
- 期刊：
- 摘要：

## 2. 论文试图解决的数学问题

## 3. 全文数学推导逐段详解
### 3.1 推导块标题待补充
- 推导目标：
- 已知条件：
- 原文关键公式：
- 详细推导：
- 每一步为什么成立：
- 原文省略了什么：
- 与后文关系：

## 4. 创新点对应的数学推导重建
### 4.1 创新点标题待补充
- 原文中的创新表述：
- 对应数学承载体：
- 从头重新推导：
- 难点是什么：
- 易错点：
- 这一创新到底新增了什么：

## 5. 仍需外部结果或无法闭合之处（如有）
"""


TEX_TEMPLATE = r"""\documentclass[journal]{IEEEtran}
\usepackage{amsmath,amssymb,amsthm,mathtools,bm}
\usepackage{xcolor}
\usepackage{fontspec}
\usepackage{xeCJK}
\usepackage[hidelinks]{hyperref}
\setmainfont{Times New Roman}
\setCJKmainfont{Songti SC}
\setCJKsansfont{Heiti SC}
\setCJKmonofont{Songti SC}
\setlength{\columnsep}{0.24in}
\interdisplaylinepenalty=2500
\definecolor{difficultyviolet}{RGB}{128,0,128}
\newcommand{\origeq}[1]{\textcolor{red}{Eq.~(#1)}}
\newcommand{\difficulty}[1]{\textcolor{difficultyviolet}{\textbf{难点：} #1}}
\newcommand{\pitfall}[1]{\textcolor{difficultyviolet}{\textbf{易错点：} #1}}
\title{论文标题中文待补充}
\author{}

\begin{document}
\maketitle

\section{文献信息}
\begin{itemize}
  \item 第一作者：
  \item 所属机构（中文）：
  \item 期刊：
  \item 摘要：
\end{itemize}

\section{论文试图解决的数学问题}

\section{全文数学推导逐段详解}
\subsection{推导块标题待补充}
\begin{itemize}
  \item 推导目标：
  \item 已知条件：
  \item 原文关键公式：
  \item 详细推导：
  \item 每一步为什么成立：
  \item 原文省略了什么：
  \item 与后文关系：
\end{itemize}

\section{创新点对应的数学推导重建}
\subsection{创新点标题待补充}
\begin{itemize}
  \item 原文中的创新表述：
  \item 对应数学承载体：
  \item 从头重新推导：
  \item 难点是什么：
  \item 易错点：
  \item 这一创新到底新增了什么：
\end{itemize}

\section{仍需外部结果或无法闭合之处（如有）}

\end{document}
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a sibling output folder for an applied-math paper derivation report.",
    )
    parser.add_argument("pdf_path", help="Path to the source PDF")
    parser.add_argument(
        "--slug",
        help="Optional folder slug; defaults to <pdf-stem>-derivation-output",
    )
    args = parser.parse_args()

    pdf_path = Path(args.pdf_path).expanduser().resolve()
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    folder_name = args.slug or f"{slugify(pdf_path.stem)}-derivation-output"
    output_dir = pdf_path.parent / folder_name
    report_md = output_dir / "report.md"
    report_tex = output_dir / "report.tex"

    output_dir.mkdir(parents=True, exist_ok=True)

    if not report_md.exists():
        report_md.write_text(MD_TEMPLATE, encoding="utf-8")

    if not report_tex.exists():
        report_tex.write_text(TEX_TEMPLATE, encoding="utf-8")

    print(f"output_dir={output_dir}")
    print(f"report_md={report_md}")
    print(f"report_tex={report_tex}")
    print(f"report_pdf={output_dir / 'report.pdf'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
