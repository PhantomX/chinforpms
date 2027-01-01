%global vc_url  https://git.dec05eba.com/%{name}

Name:           gpu-screen-recorder-ui
Version:        2.0.6
Release:        1%{?dist}
Summary:        A fullscreen overlay UI for GPU Screen Recorder

License:        GPL-3.0-or-later
URL:            %{vc_url}/about

Source0:        https://dec05eba.com/snapshot/%{name}.git.%{version}.tar.gz

BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  fonts-srpm-macros
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xcomposite)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xi)
# gsr-video-player'
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavfilter)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswresample)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(opengl)
# mglpp
BuildRequires:  pkgconfig(libglvnd)
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  pkgconfig(libpulse-simple)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(xrender)

Requires:       google-noto-sans-fonts
Requires:       gpu-screen-recorder%{?_isa}
Requires:       gpu-screen-recorder-notification%{?_isa}
Requires:       gsettings-desktop-schemas

Provides:       bundled(mglpp) = 1.1.0


%description
GPU Screen Recorder UI is a fullscreen overlay UI for GPU Screen Recorder in
the style of ShadowPlay.


%prep
%autosetup -c -p1

sed -e '/licenses_path/d' -i meson.build

rm -rf fonts
sed \
  -e '/update_desktop_database/d' \
  -i meson.build


%build
%meson \
  -Dcapabilities=false \
%{nil}

%meson_build


%install
%meson_install


%check
%meson_test
desktop-file-validate %{buildroot}%{_datadir}/applications/gpu-screen-recorder.desktop


%files
%license LICENSE
%license external_licenses/LICENSE-*
%doc README.md
%caps(cap_setuid+ep) %{_bindir}/gsr-global-hotkeys
%{_bindir}/gsr-game-tracker
%{_bindir}/gsr-ui
%{_bindir}/gsr-ui-cli
%{_bindir}/gsr-wayland-bridge
%{_libexecdir}/gsr-ui/gsr-video-editor
%{_libexecdir}/gsr-ui/gsr-video-metadata
%{_libexecdir}/gsr-ui/gsr-video-player
%{_libexecdir}/gsr-ui/gsr-video-thumbnailer
%{_datadir}/gsr-ui
%{_datadir}/applications/gpu-screen-recorder.desktop
%{_datadir}/icons/hicolor/*/*/gpu-screen-recorder.*
%{_mandir}/man1/*.1*


%changelog
* Thu Dec 31 2026 Phantom X <megaphantomx at hotmail dot com> - 2.0.6-1
- 2.0.6

* Wed Dec 02 2026 Phantom X <megaphantomx at hotmail dot com> - 2.0.1-1
- 2.0.1

* Thu Nov 05 2026 Phantom X <megaphantomx at hotmail dot com> - 1.15.1-1
- 1.15.1

* Tue Oct 13 2026 Phantom X <megaphantomx at hotmail dot com> - 1.14.0-1
- 1.14.0

* Tue Sep 15 2026 Phantom X <megaphantomx at hotmail dot com> - 1.13.9-1
- 1.13.9

* Thu Aug 13 2026 Phantom X <megaphantomx at hotmail dot com> - 1.13.5-1
- 1.13.5

* Sun Jun 07 2026 Phantom X <megaphantomx at hotmail dot com> - 1.12.5-1
- 1.12.5

* Sat May 02 2026 Phantom X <megaphantomx at hotmail dot com> - 1.11.7-1
- 1.11.7

* Tue Mar 24 2026 Phantom X <megaphantomx at hotmail dot com> - 1.10.9-1
- 1.10.9

* Tue Feb 17 2026 Phantom X <megaphantomx at hotmail dot com> - 1.10.8-1
- 1.10.8

* Sat Feb 07 2026 Phantom X <megaphantomx at hotmail dot com> - 1.10.7-1
- 1.10.7

* Tue Sep 16 2025 Phantom X <megaphantomx at hotmail dot com> - 1.7.5-1
- 1.7.5

* Sat May 17 2025 Phantom X <megaphantomx at hotmail dot com> - 1.6.3-1
- 1.6.3

* Wed Mar 19 2025 Phantom X <megaphantomx at hotmail dot com> - 1.3.0-1
- 1.3.0

* Wed Jan 01 2025 Phantom X <megaphantomx at hotmail dot com> - 1.0.3-1
- Initial spec
