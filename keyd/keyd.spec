Name:           keyd
Version:        2.6.0
Release:        1%{?dist}
Summary:        A key remapping daemon

License:        MIT
URL:            https://github.com/rvaiya/%{name}

Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  systemd-rpm-macros
BuildRequires:  kernel-headers


%description
%{summary}.


%prep
%autosetup -p1

sed \
  -e '/^COMMIT/d' \
  -e 's|\\ \\(\$(COMMIT)\\)||g' \
  -e 's| -O3||g' \
  -e '/groupadd/d' \
  -e '/share\/doc/d' \
  -e '/data\/gnome/d' \
  -i Makefile


%build
%make_build PREFIX=%{_prefix}


%install
%make_install PREFIX=%{_prefix} FORCE_SYSTEMD=1

install -pm0755 scripts/dump-xkb-config %{buildroot}%{_datadir}/%{name}
install -pm0755 scripts/generate_xcompose %{buildroot}%{_datadir}/%{name}

gunzip %{buildroot}%{_mandir}/man1/*.gz


%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun_with_restart %{name}.service


%files
%license LICENSE
%doc README.md examples
%dir %{_sysconfdir}/%{name}
%{_bindir}/%{name}
%{_bindir}/%{name}-application-mapper
%{_datadir}/%{name}
%{_unitdir}/%{name}.service
%{_sysusersdir}/%{name}.conf
%{_mandir}/man1/%{name}.*
%{_mandir}/man1/%{name}-application-mapper.*


%changelog
* Thu Dec 10 2026 Phantom X <megaphantomx at hotmail dot com> - 2.6.0-1
- Initial spec

