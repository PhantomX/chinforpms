Name:           hydrocarbon
Version:        0.1.2
Release:        1%{?dist}
Summary:        Simple, self-contained C++23 HTTP library

License:        MIT
URL:            https://github.com/crueter/%{name}

Source0:        %{url}/archive/%{version}/%{name}-%{version}.tar.gz

Patch0:         0001-cmake-add-soversion.patch

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(libcrypto)
BuildRequires:  pkgconfig(libssl)


%description
Pure synchronous, self-contained C++23 HTTP and HTTPS 1.1 library.


%package devel
Summary:        %{summary} development files
Requires:       %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description devel
The %{name}-devel package contains the development files needed for 
development with %{name} library.


%prep
%autosetup -p1

%build
%cmake \
  -DHYDROCARBON_BUILD_TESTS:BOOL=OFF \
%{nil}

%cmake_build


%install
%cmake_install


%files
%license LICENSE*
%doc README.md
%{_libdir}/*.so.*

%files devel
%{_includedir}/%{name}/
%{_libdir}/cmake/%{name}/
%{_libdir}/*.so


%changelog
* Sat Dec 26 2026 Phantom X <megaphantomx at hotmail dot com> - 0.1.2-1
- Initial spec
