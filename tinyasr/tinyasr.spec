%bcond check 0

%global commit bd8e59900de75a18ce1dc0041d6afb703a53c117
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global date 20261211
%bcond snapshot 1

%if %{with snapshot}
%global dist .%{date}git%{shortcommit}%{?dist}
%endif

%global soname_ver 0

Name:           tinyasr
Version:        0.1.0
Release:        2%{?dist}
Summary:        Rust library for running small Zipformer models

URL:            https://github.com/dkaraush/%{name}
License:        GPL-3.0-or-later

%if %{with snapshot}
Source0:        %{url}/archive/%{commit}/%{name}-%{shortcommit}.tar.gz
%else
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
%endif

Patch0:         0001-Enable-cargo-c-and-install-C-header.patch

ExclusiveArch:  %{rust_arches}

BuildRequires:  cargo-rpm-macros
BuildRequires:  cargo-c
BuildRequires:  gcc

%description
Tiny Automatic Speech Recognition library for running new trained Zipformer2 and
Zapformer models, aimed to bring accurate on device speech recognition with
small to download models.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.


%prep
%autosetup %{?with_snapshot:-n %{name}-%{commit}} -p1

%cargo_prep


%build
%{cargo_cbuild} --library-type cdylib


%install
%{cargo_cinstall} --library-type cdylib


%if %{with check}
%check
%cargo_test
%endif


%files
%doc README.md
%license LICENSE
%{_libdir}/lib%{name}.so.*

%files devel
%{_includedir}/%{name}.h
%{_libdir}/lib%{name}.so
%{_libdir}/pkgconfig/%{name}.pc


%changelog
* Tue Dec 08 2026 Phantom X <megaphantomx at hotmail dot com> - 0.1.0-1.20261125gite034289
- Initial spec

