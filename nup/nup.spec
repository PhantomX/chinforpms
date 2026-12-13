%{?!python3_pkgversion:%global python3_pkgversion 3}

%global commit a4840f06c94ddeb414eea5b33c9704ffe995f11c
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global date 20261106

BuildArch:      noarch

%global dist .%{date}git%{shortcommit}%{?dist}

Name:           nup
Version:        0.1.0
Release:        1%{?dist}
Summary:        Reference implementation of the NUP (NX Package) container format

License:        MIT
URL:            https://github.com/a55uka/%{name}

Source0:        %{url}/archive/%{commit}/%{name}-%{shortcommit}.tar.gz

BuildRequires:  python%{python3_pkgversion}-devel

%description
NUP is a clean-room container format for unencrypted NX game dumps.


%prep
%autosetup -n %{name}-%{commit} -p1

mv tools/nup/* .

sed -e 's|../../LICENSE|LICENSE|g' -i pyproject.toml

%generate_buildrequires
%pyproject_buildrequires -r

%build
%pyproject_wheel


%install
%pyproject_install

%pyproject_save_files %{name}


%files -f %{pyproject_files}
%license LICENSE
%doc README.md
%{_bindir}/%{name}


%changelog
* Sun Dec 13 2026 Phantom X <megaphantomx at hotmail dot com> - 0.1.0-1.20261106gita4840f0
- Initial spec
