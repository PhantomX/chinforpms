%global vc_url  https://git.dec05eba.com/%{name}

Name:           gpu-screen-recorder
Version:        6.2.5
Release:        1%{?dist}
Summary:        A shadowplay-like screen recorder

License:        GPL-3.0-or-later AND MIT
URL:            %{vc_url}/about

Source0:        https://dec05eba.com/snapshot/%{name}.git.%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  systemd
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavfilter)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswresample)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libspa-0.2)
BuildRequires:  pkgconfig(libcap)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libglvnd)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libva-drm)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xdamage)
BuildRequires:  pkgconfig(xcomposite)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  cmake(VulkanHeaders)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-egl)

Suggests:       (mesa-dri-drivers or mesa-dri-drivers-freeworld)
Suggests:       libva-intel-driver
Suggests:       intel-media-driver


%description
GPU Screen Recorder is a screen recorder that has minimal impact on system
performance by recording your monitor using the GPU only.

%package        devel
Summary:        Development files for %{name} plugins
Requires:       %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description devel
Development files for %{name} plugins.


%prep
%autosetup -c -p1

sed -e '/share\/licenses/d' -i meson.build

%build
%meson \
  -Dcapabilities=false \
%{nil}

%meson_build


%install
%meson_install

%check
%meson_test


%files
%license LICENSE
%license external_licenses/LICENSE-*
%doc README.md
%{_bindir}/gpu-screen-recorder
%{_bindir}/gsr-cli
%caps(cap_sys_admin+ep) %{_bindir}/gsr-kms-server
%{_modprobedir}/gsr-nvidia.conf
%{_userunitdir}/%{name}.service
%{_datadir}/%{name}
%{_mandir}/man1/*.1*

%files devel
%{_includedir}/gsr/plugin.h


%changelog
* Thu Dec 31 2026 Phantom X <megaphantomx at hotmail dot com> - 6.2.5-1
- 6.2.5

* Wed Dec 02 2026 Phantom X <megaphantomx at hotmail dot com> - 6.2.1-1
- 6.2.1

* Thu Nov 05 2026 Phantom X <megaphantomx at hotmail dot com> - 6.1.7-1
- 6.1.7

* Tue Oct 13 2026 Phantom X <megaphantomx at hotmail dot com> - 6.1.4-1
- 6.1.4

* Sun Sep 20 2026 Phantom X <megaphantomx at hotmail dot com> - 6.1.2-2
- ffmpeg rebuild

* Tue Sep 15 2026 Phantom X <megaphantomx at hotmail dot com> - 6.1.2-1
- 6.1.2

* Thu Aug 13 2026 Phantom X <megaphantomx at hotmail dot com> - 6.0.0-1
- 6.0.0

* Sat May 02 2026 Phantom X <megaphantomx at hotmail dot com> - 5.13.4-1
- 5.13.4

* Fri Mar 20 2026 Phantom X <megaphantomx at hotmail dot com> - 5.12.5-1
- 5.12.5

* Tue Feb 17 2026 Phantom X <megaphantomx at hotmail dot com> - 5.12.4-1
- 5.12.4

* Sat Feb 07 2026 Phantom X <megaphantomx at hotmail dot com> - 5.12.3-1
- 5.12.3

* Tue Sep 16 2025 Phantom X <megaphantomx at hotmail dot com> - 5.6.8-1
- 5.6.8
- devel package

* Sat May 17 2025 Phantom X <megaphantomx at hotmail dot com> - 5.5.3-1
- 5.5.3

* Wed Mar 19 2025 Phantom X <megaphantomx at hotmail dot com> - 5.3.3-1
- 5.3.3

* Wed Jan 01 2025 Phantom X <megaphantomx at hotmail dot com> - 5.0.0-1
- Initial spec
