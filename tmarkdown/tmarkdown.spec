%bcond check 0

%global commit dd7cf4866be733acc1e22becc257143f4720c198
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global date 20261207
%bcond snapshot 1

%if %{with snapshot}
%global dist .%{date}git%{shortcommit}%{?dist}
%endif

Name:           tmarkdown
Version:        0.1.0
Release:        1%{?dist}
Summary:        The Markdown parser of cmark-gfm in safe Rust, for Telegram Desktop

URL:            https://github.com/desktop-app/%{name}
License:        MIT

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
%{summary}.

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
%{_libdir}/lib%{name}_c.so.*

%files devel
%{_includedir}/%{name}.h
%{_libdir}/lib%{name}_c.so
%{_libdir}/pkgconfig/%{name}_c.pc


%changelog
* Tue Dec 08 2026 Phantom X <megaphantomx at hotmail dot com> - 0.1.0-1.20261207gitdd7cf48
- Initial spec
