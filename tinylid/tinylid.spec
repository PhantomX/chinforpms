%bcond check 0

%global commit 3aa39d3ffd3fd25c15be35de1fbc8c2646fef238
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global date 20261207
%bcond snapshot 1

%if %{with snapshot}
%global dist .%{date}git%{shortcommit}%{?dist}
%endif

%global soname_ver 0

Name:           tinylid
Version:        0.1.0
Release:        1%{?dist}
Summary:        Rust library for spoken language identification from audio speech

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
Tiny Language Identification from audio speech for 58 languages, as a 4.4 MB
quantized model (3.9 MB gzipped) that runs on device.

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
* Mon Dec 07 2026 Phantom X <megaphantomx at hotmail dot com> - 0.1.0-1.20261207git3aa39d3
- Initial spec

