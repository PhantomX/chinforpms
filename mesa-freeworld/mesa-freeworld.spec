# Disable this, like mesa full package.
%global _lto_cflags %{nil}

%if !0%{?rhel}
%global with_r600 1
%endif
%global base_vulkan amd

%ifarch %{ix86} x86_64
%global intel_platform_vulkan ,intel
%endif
%ifarch x86_64
%global with_intel_vk_rt 1
%endif

%ifarch %{valgrind_arches}
%bcond valgrind 1
%else
%bcond valgrind 0
%endif

%global vulkan_drivers %{?base_vulkan}%{?intel_platform_vulkan}

%global commit 94ed71dad161edb01ee7acaae02e555af3e5dcac
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global date 20231012
%bcond snapshot 0

%if %{with snapshot}
%global dist .%{date}git%{shortcommit}%{?dist}
%endif

# Set to build with versioned LLVM packages
%dnl %global llvm_pkgver 16

%global pkgname mesa
%global vc_url  https://gitlab.freedesktop.org/mesa/mesa

%global ver     %%{lua:ver = string.gsub(rpm.expand("%{version}"), "~", "-"); print(ver)}

Name:           %{pkgname}-freeworld
Summary:        Mesa-based video acceleration drivers - freeworld
# If rc, use "~" instead "-", as ~rc1
Version:        26.3.3
Release:        100%{?dist}

Epoch:          100

License:        MIT
URL:            https://www.mesa3d.org

%if %{with snapshot}
Source0:        %{vc_url}/-/archive/%{commit}/%{pkgname}-%{commit}.tar.bz2#/%{pkgname}-%{shortcommit}.tar.bz2
%else
Source0:        https://archive.mesa3d.org/%{pkgname}-%{ver}.tar.xz
%endif
Source2:        org.mesa3d.dri.freeworld.metainfo.xml
Source3:        org.mesa3d.vulkan.freeworld.metainfo.xml

Patch0:         0001-Rename-libraries-for-freeworld.patch

ExcludeArch:    s390x

BuildRequires:  meson >= 1.4.0
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gettext
%dnl BuildRequires:  patchutils


BuildRequires:  kernel-headers
BuildRequires:  systemd-devel
# We only check for the minimum version of pkgconfig(libdrm) needed so that the
# SRPMs for each arch still have the same build dependencies. See:
# https://bugzilla.redhat.com/show_bug.cgi?id=1859515
BuildRequires:  pkgconfig(libdrm) >= 2.4.133
BuildRequires:  pkgconfig(libunwind)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(zlib) >= 1.2.3
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(libdisplay-info)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.34
BuildRequires:  pkgconfig(wayland-client) >= 1.18
BuildRequires:  pkgconfig(wayland-server) >= 1.18
BuildRequires:  pkgconfig(wayland-egl-backend) >= 3
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xdamage) >= 1.1
BuildRequires:  pkgconfig(xfixes) >= 2.0
BuildRequires:  pkgconfig(xcb-glx) >= 1.8.1
BuildRequires:  pkgconfig(xxf86vm)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(x11-xcb)
BuildRequires:  pkgconfig(xcb-dri2) >= 1.8
BuildRequires:  pkgconfig(xcb-dri3) >= 1.13
BuildRequires:  pkgconfig(xcb-present)
BuildRequires:  pkgconfig(xcb-sync)
BuildRequires:  pkgconfig(xshmfence) >= 1.1
BuildRequires:  pkgconfig(dri2proto) >= 2.8
BuildRequires:  pkgconfig(glproto) >= 1.4.14
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xcb-randr)
BuildRequires:  pkgconfig(xrandr) >= 1.3
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  pkgconfig(vdpau) >= 1.1
BuildRequires:  pkgconfig(libva) >= 1.8.0
BuildRequires:  pkgconfig(libelf)
BuildRequires:  pkgconfig(libglvnd) >= 1.3.2
BuildRequires:  llvm%{?llvm_pkgver}-devel >= 18.0.0
BuildRequires:  clang%{?llvm_pkgver}-devel
BuildRequires:  pkgconfig(libclc)
BuildRequires:  pkgconfig(SPIRV-Tools)
BuildRequires:  pkgconfig(LLVMSPIRVLib)
BuildRequires:  spirv-llvm-translator%{?llvm_pkgver}-devel
BuildRequires:  bindgen
%if 0%{?rhel}
BuildRequires:  rust-toolset
%else
BuildRequires:  cargo-rpm-macros
%endif
%if %{with valgrind}
BuildRequires:  pkgconfig(valgrind)
%endif
BuildRequires:  python3-devel
BuildRequires:  python3-mako
BuildRequires:  python3-pyyaml
BuildRequires:  vulkan-headers
BuildRequires:  glslang
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(DirectX-Headers) >= 1.619.1

%description
%{summary}.

%package -n     %{pkgname}-dri-drivers-freeworld
Summary:        Mesa-based DRI drivers - freeworld
Requires:       %{pkgname}-filesystem%{?_isa} = %{version}
Requires:       %{pkgname}-dri-drivers%{?_isa} = %{version}
Requires:       libva%{?_isa}
Obsoletes:      %{pkgname}-dri-drivers-freeworld < %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      %{pkgname}-va-drivers-freeworld < %{?epoch:%{epoch}:}%{version}-%{release}
Provides :      %{pkgname}-va-drivers-freeworld = %{?epoch:%{epoch}:}%{version}-%{release}
Provides :      %{pkgname}-va-drivers-freeworld%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      %{pkgname}-vdpau-drivers-freeworld < %{?epoch:%{epoch}:}%{version}-%{release}
Enhances:       %{pkgname}-dri-drivers%{?_isa}

%description -n %{pkgname}-dri-drivers-freeworld
%{summary}.


%package -n     %{pkgname}-vulkan-drivers-freeworld
Summary:        Mesa Vulkan drivers - freeworld
Requires:       %{pkgname}-filesystem%{?_isa} = %{version}
Provides:       %{pkgname}-vulkan-drivers-free = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       %{pkgname}-vulkan-drivers-free%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Conflicts:      %{pkgname}-vulkan-drivers-free%{?_isa}
Enhances:       %{pkgname}-vulkan-drivers%{?_isa}

%description -n %{pkgname}-vulkan-drivers-freeworld
%{summary}.


%prep
%autosetup -n %{pkgname}-%{?with_snapshot:%{commit}}%{!?with_snapshot:%{ver}} -N -p1
%autopatch -M 999 -p1

filterdiff_command(){
  filterdiff -p1 -x '.pick_status.json' "$1" | %{__scm_apply_patch -p1 -q}
}

%dnl for patch in %{P:1001} ;do
%dnl   filterdiff_command "$patch"
%dnl done

echo %{version}-freeworld > VERSION

%build
%meson \
  -Dva-libs-path=%{_libdir}/dri-freeworld \
  -Dplatforms=x11,wayland \
  -Dgallium-drivers=virgl,nouveau,radeonsi%{?with_r600:,r600},d3d12 \
  -Dgallium-va=enabled \
  -Dteflon=false \
  -Dgallium-rusticl=false \
  -Dvulkan-drivers=%{?vulkan_drivers} \
  -Dvideo-codecs=h264dec,h264enc,h265dec,h265enc,vc1dec,av1dec,av1enc,vp9dec \
  -Dgles1=disabled \
  -Dgles2=disabled \
  -Dopengl=true \
  -Dgbm=disabled \
  -Dglx=dri \
  -Degl=enabled \
  -Dglvnd=enabled \
  -Dintel-rt=%{?with_intel_vk_rt:enabled}%{!?with_intel_vk_rt:disabled} \
  -Dgallium-mediafoundation=disabled \
  -Dmicrosoft-clc=disabled \
  -Dllvm=enabled \
  -Dshared-llvm=enabled \
  -Dvalgrind=%{?with_valgrind:enabled}%{!?with_valgrind:disabled} \
  -Db_ndebug=true \
  -Dbuild-tests=false \
  -Dlmsensors=disabled \
  -Dandroid-libbacktrace=disabled \
%ifarch %{ix86}
  -Dglx-read-only-text=true \
%endif
  -Dspirv-tools=enabled \
  %{nil}

%meson_build


%install
%meson_install

mv %{buildroot}%{_libdir}/libgallium-*-freeworld.so .
mv %{buildroot}%{_libdir}/libvulkan*_freeworld.so .

rm -rf %{buildroot}%{_libdir}/*.so*
rm -rf %{buildroot}%{_libdir}/dri
mv lib{gallium,vulkan}*freeworld.so %{buildroot}%{_libdir}/
rm -rf %{buildroot}%{_libdir}/pkgconfig
rm -rf %{buildroot}%{_includedir}
rm -rf %{buildroot}%{_datadir}/{drirc.d,glvnd}

# install Appdata files
mkdir -p %{buildroot}%{_metainfodir}
install -pm0644 %{S:2} %{buildroot}%{_metainfodir}
install -pm0644 %{S:3} %{buildroot}%{_metainfodir}


%files -n %{pkgname}-dri-drivers-freeworld
%license docs/license.rst
%{_libdir}/libgallium-*-freeworld.so
%{_libdir}/dri-freeworld/nouveau_drv_video.so
%{_libdir}/dri-freeworld/virtio_gpu_drv_video.so
%if 0%{?with_r600}
%{_libdir}/dri-freeworld/r600_drv_video.so
%endif
%{_libdir}/dri-freeworld/d3d12_drv_video.so
%{_libdir}/dri-freeworld/radeonsi_drv_video.so
%{_metainfodir}/org.mesa3d.dri.freeworld.metainfo.xml

%files -n %{pkgname}-vulkan-drivers-freeworld
%license docs/license.rst
%{_datadir}/vulkan/icd.d/radeon_icd.*.json
%{_libdir}/libvulkan_radeon_freeworld.so
%ifarch %{ix86} x86_64
%{_libdir}/libvulkan_intel_freeworld.so
%{_datadir}/vulkan/icd.d/intel_icd.*.json
%endif
%{_metainfodir}/org.mesa3d.vulkan.freeworld.metainfo.xml


%changelog
* Tue Dec 22 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.3.3-100
- 26.3.3

* Wed Dec 09 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.3.2-100
- 26.3.2

* Wed Nov 18 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.3.1-100
- 26.3.1

* Tue Nov 10 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.3.0-100
- 26.3.0

* Wed Oct 28 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.2.6-100
- 26.2.6

* Wed Oct 14 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.2.5-100
- 26.2.5

* Sun Oct 04 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.2.4-100
- 26.2.4

* Fri Sep 04 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.2.2-100
- 26.2.2

* Thu Aug 20 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.2.1-100
- 26.2.1

* Sun Aug 09 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.2.0-100
- 26.2.0

* Wed Jul 29 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.1.6-100
- 26.1.6

* Thu Jul 16 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.1.5-100
- 26.1.5

* Wed Jul 01 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.1.4-100
- 26.1.4

* Thu Jun 18 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.1.3-100
- 26.1.3

* Wed Jun 03 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.1.2-100
- 26.1.2

* Wed May 20 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.1.1-100
- 26.1.1

* Thu May 07 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.1.0-100
- 26.1.0

* Thu Apr 30 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.0.6-100
- 26.0.6

* Wed Apr 15 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.0.5-100
- 26.0.5

* Wed Apr 01 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.0.4-100
- 26.0.4

* Thu Mar 19 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.0.3-100
- 26.0.3

* Thu Mar 12 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.0.2-100
- 26.0.2

* Wed Feb 25 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.0.1-100
- 26.0.1

* Wed Feb 11 2026 Phantom X <megaphantomx at hotmail dot com> - 100:26.0.0-100
- 26.0.0

* Sat Feb 07 2026 Phantom X <megaphantomx at hotmail dot com> - 100:25.3.5-100
- 25.3.5

* Thu Feb 05 2026 Phantom X <megaphantomx at hotmail dot com> - 100:25.3.4-101
- Set vulkan-drivers to replace mesa ones

* Sat Jan 24 2026 Phantom X <megaphantomx at hotmail dot com> - 100:25.3.4-100
- 25.3.4

* Mon Jan 19 2026 Phantom X <megaphantomx at hotmail dot com> - 100:25.3.3-100
- 25.3.3

* Thu Dec 18 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.3.2-100
- 25.3.2

* Thu Dec 04 2025 Phantom X <megaphantomx at hotmail dot com> - 25.3.1-100
- 25.3.1

* Sat Nov 29 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.3.0-101
- Upstream fixes

* Sat Nov 15 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.3.0-100
- 25.3.0
- Obsoletes vdpau
- Add vulkan-drivers-freeworld package
- Packages do not replace mesa ones anymore

* Wed Nov 12 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.2.7-100
- 25.2.7

* Wed Oct 29 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.2.6-100
- 25.2.6

* Wed Oct 15 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.2.5-100
- 25.2.5

* Sun Oct 12 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.2.4-100
- 25.2.4

* Thu Sep 18 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.2.3-100
- 25.2.3

* Wed Sep 03 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.2.2-100
- 25.2.2

* Wed Aug 20 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.2.1-100
- 25.2.1

* Sun Aug 10 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.2.0-100
- 25.2.0

* Wed Jul 30 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.1.7-100
- 25.1.7

* Wed Jul 16 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.1.6-100
- 25.1.6

* Wed Jul 02 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.1.5-100
- 25.1.5

* Thu Jun 19 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.1.4-100
- 25.1.4

* Sat Jun 07 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.1.3-100
- 25.1.3

* Wed Jun 04 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.1.2-100
- 25.1.2

* Wed May 21 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.1.1-100
- 25.1.1

* Wed May 07 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.1.0-100
- 25.1.0

* Wed Apr 30 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.1.0~rc3-100
- 25.1.0-rc3

* Thu Apr 17 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.0.4-100
- 25.0.4

* Wed Apr 02 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.0.3-100
- 25.0.3

* Thu Mar 20 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.0.2-100
- 25.0.2

* Thu Mar 06 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.0.1-100
- 25.0.1

* Wed Feb 19 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.0.0-100
- 25.0.0

* Wed Feb 12 2025 Phantom X <megaphantomx at hotmail dot com> - 100:25.0.0~rc3-100
- 25.0.0-rc3

* Thu Jan 23 2025 Phantom X <megaphantomx at hotmail dot com> - 100:24.3.4-100
- 24.3.4

* Fri Jan 03 2025 Phantom X <megaphantomx at hotmail dot com> - 100:24.3.3-100
- 24.3.3

* Thu Dec 19 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.3.2-100
- 24.3.2

* Thu Dec 05 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.3.1-100
- 24.3.1

* Thu Nov 21 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.3.0-100
- 24.3.0

* Wed Nov 13 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.3.0~rc2-100
- 24.3.0-rc2

* Sat Nov 09 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.3.0~rc1-100
- 24.3.0-rc1

* Wed Oct 30 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.2.6-100
- 24.2.6

* Wed Oct 16 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.2.5-100
- 24.2.5

* Thu Oct 03 2024 Phantom X <megaphantomx at hotmail dot com> - 24.2.4-100
- 24.2.4

* Wed Sep 18 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.2.3-100
- 24.2.3

* Fri Sep 06 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.2.2-100
- 24.2.2

* Thu Aug 29 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.2.1-100
- 24.2.1

* Wed Jul 31 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.1.5-100
- 24.1.5

* Thu Jul 18 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.1.4-100
- 24.1.4

* Wed Jul 03 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.1.3-100
- 24.1.3

* Wed Jun 19 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.1.2-100
- 24.1.2

* Wed Jun 05 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.1.1-100
- 24.1.1

* Wed May 22 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.1.0-100
- 24.1.0

* Wed May 08 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.0.7-100
- 24.0.7

* Thu Apr 25 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.0.6-100
- 24.0.6

* Thu Apr 11 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.0.5-100
- 24.0.5

* Thu Mar 28 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.0.4-100
- 24.0.4

* Thu Mar 14 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.0.3-100
- 24.0.3

* Wed Feb 28 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.0.2-100
- 24.0.2

* Thu Feb 15 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.0.1-100
- 24.0.1

* Thu Feb 01 2024 Phantom X <megaphantomx at hotmail dot com> - 100:24.0.0-100
- 23.4.0

* Thu Jan 25 2024 Phantom X <megaphantomx at hotmail dot com> - 100:23.3.4-100
- 23.3.4

* Thu Jan 11 2024 Phantom X <megaphantomx at hotmail dot com> - 100:23.3.3-100
- 23.3.3

* Thu Dec 28 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.3.2-100
- 23.3.2

* Wed Dec 13 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.3.1-100
- 23.3.1

* Wed Nov 29 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.3.0-100
- 23.3.0

* Sat Nov 25 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.3.0~rc5-100
- 23.3.0-rc5

* Thu Nov 16 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.3.0~rc4-100
- 23.3.0-rc4

* Thu Nov 09 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.3.0~rc3-100
- 23.3.0-rc3

* Fri Sep 29 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.2.1-100
- 23.2.1

* Tue Sep 05 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.2.0~rc3-100.20230905gitc111021
- 23.2.0-rc3

* Sat Jul 29 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.2.0-100
- 23.2.0

* Fri Jul 21 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.4-100
- 23.1.4

* Thu Jun 22 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.3-100
- 23.1.3

* Thu Jun 08 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.2-100
- 23.1.1

* Sun May 28 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.1-101
- Disable LTO for the time

* Fri May 26 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.1-100
- 23.1.1

* Wed May 10 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.0-100
- 23.1.0

* Thu May 04 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.0~rc4-100
- 23.1.0-rc4

* Thu Apr 27 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.0~rc3-100
- 23.1.0-rc3

* Wed Apr 19 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.0~rc2-100
- 23.1.0-rc2

* Sat Apr 15 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.1.0~rc1-100
- 23.1.0-rc1

* Thu Apr 13 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.0.2-2.20230413git7d0aee9
- Rebuild (llvm)

* Fri Apr 07 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.0.2-1
- 23.0.2

* Sat Mar 25 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.0.1-100
- 23.0.1

* Fri Mar 24 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.0.0-102.20230323git032a428
- Reenable LTO

* Thu Feb 23 2023 Phantom X - 100:23.0.0-100
- 23.0.0

* Fri Feb 17 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.0.0~rc5-100.20230216git07b9046
- 23.0.0-rc5

* Thu Feb 02 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.0.0~rc4-100.20230201git8bb100f
- 23.0.0-rc4

* Thu Jan 26 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.0.0~rc3-100.20230126git406ef42
- 23.0.0-rc3

* Thu Jan 19 2023 Phantom X <megaphantomx at hotmail dot com> - 100:23.0.0~rc2-100.20230119git41648b0
- 23.0.0-rc2

* Thu Jan 12 2023 Phantom X <megaphantomx at hotmail dot com> - 22.3.3-1
- 22.3.3

* Sat Dec 31 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.3.2-100
- 22.3.2

* Thu Dec 15 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.3.1-100
- 22.3.1

* Thu Dec 01 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.3.0-100
- 22.3.0

* Thu Nov 24 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.3.0~rc4-100
- 22.3.0-rc4

* Sat Nov 19 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.3.0~rc3-100
- 22.3.0~rc3

* Thu Nov 17 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.2.4-100
- 22.2.4

* Thu Nov 10 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.2.3-101
- RPMFusion sync

* Wed Nov 09 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.2.3-100
- 22.2.3

* Wed Oct 19 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.2.2-100
- 22.2.2

* Wed Oct 12 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.2.1-100
- 22.2.1

* Wed Oct 05 2022 Phantom X <megaphantomx at hotmail dot com> - 100:22.2.0-101.202201004gitd4d47ef
- Rename vaapi to va

* Sat Oct 01 2022 Phantom X <megaphantomx at hotmail dot com> - 22.2.0-100.20220929git9d1f0e8
- Initial spec
