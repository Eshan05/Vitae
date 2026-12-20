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
\input{template/packages.tex}
\input{template/formatting.tex}
\input{template/commands.tex}
