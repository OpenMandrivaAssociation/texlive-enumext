%global tl_name enumext
%global tl_revision 79230

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.2
Release:	%{tl_revision}.1
Summary:	Enumerate exercise sheets
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/enumext
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/enumext.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/enumext.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/enumext.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides enumerated list environments compatible with
tagging PDF for creating "simple exercise sheets" along with "multiple
choice questions", storing the "answers" to these in memory using the
multicol package.

