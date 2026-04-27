Name:           perl-Variable-Magic
Version:        0.64
Release:        1%{?dist}
Summary:        Associate user-defined magic to variables from Perl
Summary(ru):    Пользовательская «магия» для переменных Perl

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Variable-Magic
Source0:        https://cpan.metacpan.org/authors/id/V/VP/VPIT/Variable-Magic-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl-devel

Requires:       perl(Carp)
Requires:       perl(XSLoader)

%{?perl_default_filter}

%description
Magic is Perl's mechanism for enhancing variables by attaching extra data and
hooking operations such as access, assignment, or destruction. This module lets
you associate your own user-defined magic with variables without using Perl's C
API directly.

%description -l ru
«Магия» — механизм Perl для расширения поведения переменных: к ним можно
привязывать дополнительные данные и перехватывать операции доступа, присваивания
или уничтожения. Модуль позволяет добавлять пользовательскую «магию» к
переменным без необходимости напрямую использовать C API Perl.

%prep
%autosetup -n Variable-Magic-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    OPTIMIZE="%{optflags}" \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

find %{buildroot} -type f -name perllocal.pod -delete
find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f %{name}.files
%doc Changes CONTRIBUTING README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.64-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
