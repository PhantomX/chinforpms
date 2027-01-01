%global vc_url  https://git.dec05eba.com/%{name}

Name:           gpu-screen-recorder-notification
Version:        1.3.12
Release:        1%{?dist}
Summary:        A notification in the style of ShadowPlay

License:        GPL-3.0-or-later
URL:            %{vc_url}/about

Source0:        https://dec05eba.com/snapshot/%{name}.git.%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  fonts-srpm-macros
BuildRequires:  pkgconfig(xext)
# mglpp
BuildRequires:  pkgconfig(libglvnd)
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(xrender)

Requires:       google-noto-sans-fonts
Requires:       gsettings-desktop-schemas

Provides:       bundled(mglpp) = 1.1.0


%description
GPU Screen Recorder Notification is a notification in the style of ShadowPlay.


%prep
%autosetup -c -p1

sed -e '/licenses_path/d' -i meson.build


%build
%meson
%meson_build


%install
%meson_install


%check
%meson_test

%files
%license LICENSE
%license external_licenses/LICENSE-*
%doc README.md
%{_bindir}/gsr-notify
%{_datadir}/gsr-notify


%changelog
* Thu Dec 31 2026 Phantom X <megaphantomx at hotmail dot com> - 1.3.12-1
- 1.3.12

* Wed Dec 02 2026 Phantom X <megaphantomx at hotmail dot com> - 1.3.11-1
- 1.3.11

* Thu Nov 05 2026 Phantom X <megaphantomx at hotmail dot com> - 1.3.9-1
- 1.3.9

* Tue Sep 15 2026 Phantom X <megaphantomx at hotmail dot com> - 1.3.6-1
- 1.3.6

* Thu Aug 13 2026 Phantom X <megaphantomx at hotmail dot com> - 1.3.4-1
- 1.3.4

* Sun Jun 07 2026 Phantom X <megaphantomx at hotmail dot com> - 1.3.3-1
- 1.3.3

* Sat May 02 2026 Phantom X <megaphantomx at hotmail dot com> - 1.2.3-1
- 1.2.3

* Sun Apr 19 2026 Phantom X <megaphantomx at hotmail dot com> - 1.2.1-1
- 1.2.1

* Sat Feb 07 2026 Phantom X <megaphantomx at hotmail dot com> - 1.1.1-1
- 1.1.1

* Tue Sep 16 2025 Phantom X <megaphantomx at hotmail dot com> - 1.0.8-1
- 1.0.8

* Sat May 17 2025 Phantom X <megaphantomx at hotmail dot com> - 1.0.7-1
- 1.0.7

* Wed Mar 19 2025 Phantom X <megaphantomx at hotmail dot com> - 1.0.4-1
- 1.0.4

* Wed Jan 01 2025 Phantom X <megaphantomx at hotmail dot com> - 1.0.0-1
- Initial spec
