\NeedsTeXFormat{LaTeX2e}[2025-06-01]
\ProvidesClass{vitae}[2026/12/19 Vitae]
\ExplSyntaxOn
\keys_define:nn { vitae } {
  style .choices:nn = {classic, editorial} { \edef\vtStyle{\l_keys_choice_tl} },
  paper .choices:nn = {a4, letter} { \edef\vtPaper{\l_keys_choice_tl paper} },
  size .choices:nn = {10, 11, 12} { \edef\vtSize{\l_keys_choice_tl pt} },
  density .choices:nn = {compact, regular, relaxed} { \edef\vtDensity{\l_keys_choice_tl} },
  fonts .choices:nn = {auto, modern, pagella} { \edef\vtFonts{\l_keys_choice_tl} },
  accent .tl_set:N = \vtAccent
}
\keys_set:nn {vitae} {style=classic,paper=a4,size=11,density=regular,fonts=auto,accent=}
\ProcessKeyOptions[ vitae ]
\ExplSyntaxOff
\edef\vtLoad{\noexpand\LoadClass[\vtPaper,\vtSize]{article}}
\vtLoad
% Keep our style key out of bookmark and other package option lists.
\let\@classoptionslist\@empty
\let\@raw@classoptionslist\@empty
\RequirePackage{fontspec,microtype,geometry,xcolor,hyperref}
\tagpdfsetup{math/mathml/luamml/load=false}
\input{styles/\vtStyle.tex}
\def\vtAuto{auto}
\ifx\vtFonts\vtAuto\let\vtFonts\vtDefaultFonts\fi
\def\vtPagella{pagella}
\ifx\vtFonts\vtPagella
  \setmainfont{texgyrepagella}[Extension=.otf,UprightFont=*-regular,
    BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]
  \setsansfont{texgyreheros}[Extension=.otf,UprightFont=*-regular,
    BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]
\fi
\ifx\vtAccent\@empty\let\vtAccent\vtDefaultAccent\fi
\definecolor{accent}{HTML}{\vtAccent}
\definecolor{secondary}{HTML}{414B52}

\hypersetup{colorlinks=true,urlcolor=accent,linkcolor=accent,pdfdisplaydoctitle=true}
\urlstyle{same}
\def\vtClassicStyle{classic}
\newcommand{\headline}[1]{\ifx\vtStyle\vtClassicStyle\textls[83]{#1}\else#1\fi}
\def\vtCompact{compact}\def\vtRelaxed{relaxed}
\ifx\vtDensity\vtCompact
  \ifx\vtStyle\vtClassicStyle\def\vtGap{5pt}\else
    \geometry{left=13mm,right=13mm,top=11mm,bottom=10mm}
    \linespread{0.94}\def\vtGap{3pt}\vtCompactEditorial
  \fi
\fi
\ifx\vtDensity\vtRelaxed\linespread{1.10}\def\vtGap{10pt}\fi
\pagestyle{empty}
\setcounter{secnumdepth}{0}
\setlength{\parindent}{0pt}
\raggedbottom
\AtBeginDocument{\raggedright\hyphenpenalty=10000\clubpenalty=10000\widowpenalty=10000}

% Keep text in source order. A long label can wrap before the date.
\newcommand{\vtRow}[2]{#1\unskip\nobreak\hspace{.7em}\hfill
  \penalty50\hspace*{0pt}\hfill\mbox{\vtDate{#2}}\par}
\newcommand{\profile}[3]{%
  \def\vtAuthor{#1}%
  \hypersetup{pdfauthor={#1},pdftitle={#1 — #2}}%
  \renewcommand{\maketitle}{\vtHeader{#1}{#2}{#3}}}
\ifx\vtStyle\vtClassicStyle
  \colorlet{secondary}{black}
  \def\vtSeparator{\normalfont\textbar}
  \def\vtTitleGap{1pt}
  \def\vtSectionGap{3pt}
\else
  \def\vtSeparator{\textperiodcentered}
  \def\vtTitleGap{4pt}
  \def\vtSectionGap{5pt}
\fi
\newcommand{\email}[1]{\href{mailto:#1}{\nolinkurl{#1}}}
\newcommand{\sep}{\unskip\enspace{\color{accent}\vtSeparator}\enspace\ignorespaces}
\newcommand{\vtName}[1]{%
  \@startsection{section}{1}{0pt}{1sp}{\vtTitleGap}{\vtNameFont}*{#1}}
\newcommand{\cvsection}[1]{%
  \@startsection{subsection}{2}{0pt}{\dimexpr\vtGap+\vtSectionGap\relax}{4pt}{\vtHeading}*{#1}%
  \vtAfterHeading}
\newcommand{\entry}[4]{%
  \par\addvspace{\vtGap}\vtRow{\textbf{#1}}{#2}\nobreak
  {\color{secondary}\ifx\vtStyle\vtClassicStyle\small\itshape\def\vtDate##1{##1}\fi\vtRow{\textit{#3}}{#4}}\nobreak}
\newcommand{\dated}[2]{\par\addvspace{\vtGap}\vtRow{#1}{#2}}
\newcommand{\project}[3]{\dated{\textbf{#1}\sep{\small\emph{#2}}}{#3}\nobreak}
\newcommand{\credential}[3]{\dated{\textbf{#1}, #2}{#3}}
\newcommand{\skill}[2]{\par{\small\hspace*{10pt}\textbf{#1:} #2\par}}
\newcommand{\summary}[1]{\par\addvspace{3pt}#1\par}
\newcommand{\publication}[3]{\par\addvspace{\vtGap}%
  \ifx\vtStyle\vtClassicStyle
    \begingroup\hangindent=1.3em #1. #2. \emph{#3}\par\endgroup
  \else
    {\small\textbf{#2}\par\nobreak #1. \emph{#3}\par}%
  \fi}
\newcommand{\doi}[1]{\href{https://doi.org/#1}{\textnormal{doi\,\detokenize{#1}}}}
\newenvironment{highlights}{%
  \small\setlength{\topsep}{2pt}\setlength{\partopsep}{0pt}\begin{itemize}
    \setlength{\itemsep}{1.5pt}\setlength{\parskip}{0pt}
    \setlength{\parsep}{0pt}\setlength{\topsep}{2pt}%
}{\end{itemize}}
\setlength{\leftmargini}{0.325in}
\renewcommand{\labelitemi}{\scriptsize\textbullet}
