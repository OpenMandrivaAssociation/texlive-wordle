%global tl_name wordle
%global tl_revision 79377

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.3.1
Release:	%{tl_revision}.1
Summary:	Create wordle grids
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/wordle
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/wordle.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/wordle.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides environments (in French or English) to display
wordle grids: \begin{WordleGrid} for the English version,
\begin{GrilleSutom} for the French version.

