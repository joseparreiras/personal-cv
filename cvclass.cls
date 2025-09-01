% CV Class
% A LaTeX class for creating CVs with automatic JSON data parsing
% Language: english or portuguese

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{cvclass}[2024/12/19 CV Class with JSON Support]

% Load the article class as base
\LoadClass[a4paper,10pt]{article}

% Load modular components
\input{assets/modules/packages.tex}
\input{assets/modules/language.tex}

\ProcessOptions\relax

% Load CV data automatically
\if@cvportuguese
    \input{data/portuguese/cv_data_pt.tex}
\else
    \input{data/english/cv_data_en.tex}
\fi

% Load styling and commands
\input{assets/modules/theme.tex}
\input{assets/modules/commands.tex}

\endinput