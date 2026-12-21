%undefine _cmake_shared_libs

%bcond clang 1
%if %{with clang}
%global toolchain clang
%endif

%global with_extra_flags -O3 -Wp,-U_GLIBCXX_ASSERTIONS
%{?with_extra_flags:%global _pkg_extra_cflags %{?with_extra_flags}}
%{?with_extra_flags:%global _pkg_extra_cxxflags %{?with_extra_flags}}
%{!?_hardened_build:%global _pkg_extra_ldflags -Wl,-z,now}

%bcond avx2 0
%bcond rtmidi 0

%global commit 96a86c1e5fe7ded51873c5739b74e0670bab5dba
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global date 20261219
%bcond snapshot 1

%global commit10 683b9e31ea15eb69f1b81cc1defc7850d5f20b71
%global shortcommit10 %(c=%{commit10}; echo ${c:0:7})
%global srcname10 concurrentqueue

%global commit11 144727fad6ded3055d388dadc4072c9c25ee1891
%global shortcommit11 %(c=%{commit11}; echo ${c:0:7})
%global srcname11 imgui

%global commit12 4e4cdc711d73d9dc96c0cb9475e6951f476218e6
%global shortcommit12 %(c=%{commit12}; echo ${c:0:7})
%global srcname12 mio

%global commit13 21866938dc8288aec83f31bb02e655a0d3847cd7
%global shortcommit13 %(c=%{commit13}; echo ${c:0:7})
%global srcname13 stb

%global commit14 ab1aca5153379e52e97b85b998b66b61619b7958
%global shortcommit14 %(c=%{commit14}; echo ${c:0:7})
%global srcname14 rtmidi

%global commit15 d1d31f1adb443dcfcc11123e54e093d9b612fc29
%global shortcommit15 %(c=%{commit15}; echo ${c:0:7})
%global srcname15 volk

%if %{with snapshot}
%global dist .%{date}git%{shortcommit}%{?dist}
%endif

%global fmt_ver 11.1.0
%global rtmidi_ver 6.0.0

%global appname io.github.strikerx3.%{name}
%global pkgname Ymir

Name:           ymir
Version:        0.4.4
Release:        0.1%{?dist}
Summary:        A Sega Saturn emulator

License:        GPL-3.0-or-later AND BSD-2-Clause AND BSD-3-Clause AND MIT AND OFL-1.1
URL:            https://github.com/StrikerX3/%{pkgname}

%if %{with snapshot}
Source0:        %{url}/archive/%{commit}/%{pkgname}-%{shortcommit}.tar.gz
%else
Source0:        %{url}/archive/v%{version}/%{pkgname}-%{version}.tar.gz
%endif
Source10:       https://github.com/cameron314/%{srcname10}/archive/%{commit10}/%{srcname10}-%{shortcommit10}.tar.gz
Source11:       https://github.com/ocornut/%{srcname11}/archive/%{commit11}/%{srcname11}-%{shortcommit11}.tar.gz
Source12:       https://github.com/StrikerX3/%{srcname12}/archive/%{commit12}/%{srcname12}-%{shortcommit12}.tar.gz
Source13:       https://github.com/nothings/%{srcname13}/archive/%{commit13}/%{srcname13}-%{shortcommit13}.tar.gz
%if %{without rtmidi}
Source14:       https://github.com/thestk/%{srcname14}/archive/%{commit14}/%{srcname14}-%{shortcommit14}.tar.gz
%endif
Source15:       https://github.com/zeux/%{srcname15}/archive/%{commit15}/%{srcname15}-%{shortcommit15}.tar.gz

Patch0:         0001-Use-system-libraries.patch
Patch1:         0001-Set-SDL-application-name.patch
Patch3:         0001-Remove-update-checker.patch
Patch4:         0001-Remove-Discord-RPC-support.patch

BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  ImageMagick
BuildRequires:  cmake
BuildRequires:  ninja-build
%if %{with clang}
BuildRequires:  compiler-rt
BuildRequires:  clang
BuildRequires:  llvm
BuildRequires:  lld
%else
BuildRequires:  gcc
BuildRequires:  gcc-c++
%endif
BuildRequires:  directx-shader-compiler
BuildRequires:  cmake(cereal)
BuildRequires:  cmake(cxxopts)
BuildRequires:  cmake(date)
BuildRequires:  cmake(fmt) >= %{fmt_ver}
BuildRequires:  pkgconfig(libchdr)
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(libxxhash)
BuildRequires:  pkgconfig(nlohmann_json)
%if %{with rtmidi}
BuildRequires:  pkgconfig(rtmidi) >= %{rtmidi_ver}
%else
BuildRequires:  pkgconfig(alsa)
Provides:       bundled(rtmidi) = %{rtmidi_ver}~git%{shortcommit14}
%endif
BuildRequires:  cmake(SDL3)
BuildRequires:  cmake(SPIRV-Tools)
BuildRequires:  cmake(VulkanHeaders)
BuildRequires:  cmake(VulkanLoader)
BuildRequires:  glslang
BuildRequires:  glslc
BuildRequires:  cmake(tomlplusplus)

Requires:       vulkan-loader%{?_isa}

Requires:       hicolor-icon-theme

Provides:       bundled(concurrentqueue) = 0~git%{shortcommit10}
Provides:       bundled(imgui) = 0~git%{shortcommit11}
Provides:       bundled(mio) = 0~git%{shortcommit12}
Provides:       bundled(stb) = 0~git%{shortcommit13}
Provides:       bundled(volk) = 0~git%{shortcommit15}


%description
%{pkgname} is a Sega Saturn emulator.


%prep
%autosetup -n %{pkgname}-%{?with_snapshot:%{commit}}%{!?with_snapshot:%{version}} -p1

rm -f apps/ymir-sdl3/src/app/services/discord_rpc_service.*
rm -f apps/ymir-sdl3/src/app/services/update_checker_service.*

pushd vendor
rm -rf discord-rpc libchdr lz4 SDL3 xxHash
tar -xf %{S:10} -C concurrentqueue/ --strip-components 1
tar -xf %{S:11} -C imgui/imgui --strip-components 1
tar -xf %{S:12} -C mio/ --strip-components 1
tar -xf %{S:13} -C stb/stb --strip-components 1
tar -xf %{S:15} -C volk/volk --strip-components 1

cp -p concurrentqueue/LICENSE.md LICENSE.concurrentqueue.md
cp -p imgui/imgui/LICENSE.txt LICENSE.imgui
cp -p mio/LICENSE LICENSE.mio
cp -p stb/stb/LICENSE ../LICENSE.stb
cp -p volk/volk/LICENSE.md ../LICENSE.volk.md
popd

pushd apps/ymir-sdl3
%if %{without rtmidi}
mkdir -p rtmidi
tar -xf %{S:14} -C rtmidi/ --strip-components 1
sed -e '/find_package/s|rtmidi|rtmidi_DISABLED|g' -i CMakeLists.txt
cp -p rtmidi/LICENSE ../../vendor/LICENSE.rtmidi
%endif
popd

cp -p apps/ymir-sdl3/res/licenses/Spline_Sans/OFL.txt LICENSE.fonts

sed -e \
  '1i <?xml version="1.0" encoding="UTF-8"?>' \
  -i apps/%{name}-sdl3/res/%{appname}.xml


%build
%cmake \
%if %{with avx2}
  -DYmir_AVX2:BOOL=ON \
%endif
%if %{without snapshot}
  -DYmir_DEV_BUILD:BOOL=OFF \
%endif
  -DYmir_ENABLE_DEVLOG:BOOL=OFF \
  -DYmir_ENABLE_IMGUI_DEMO:BOOL=OFF \
  -DYmir_ENABLE_IPO:BOOL=OFF \
  -DYmir_ENABLE_SANDBOX:BOOL=OFF \
  -DYmir_ENABLE_TESTS:BOOL=OFF \
  -DYmir_ENABLE_UPDATE_CHECKS:BOOL=OFF \
  -DYmir_EXTRA_INLINING:BOOL=ON \
  -DYmir_PGO:BOOL=OFF \
%{nil}

%cmake_build


%install
mkdir -p %{buildroot}%{_bindir}
install -pm0755 %{_vpath_builddir}/apps/%{name}-sdl3/%{name}-sdl3 \
  %{buildroot}%{_bindir}/%{name}
install -pm0755 %{_vpath_builddir}/apps/ymdasm/ymdasm %{buildroot}%{_bindir}/

mkdir -p %{buildroot}%{_datadir}/applications
desktop-file-install \
  --dir %{buildroot}%{_datadir}/applications \
  --set-key="Exec" \
  --set-value="%{name} %f" \
  --set-icon="%{appname}" \
  apps/%{name}-sdl3/res/%{appname}.desktop

mkdir -p %{buildroot}%{_datadir}/icons/hicolor/256x256/apps
install -pm0644 apps/%{name}-sdl3/res/%{name}.png \
  %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/%{appname}.png
  
for res in 16 22 24 32 36 48 64 72 96 128 ;do
  dir=%{buildroot}%{_datadir}/icons/hicolor/${res}x${res}/apps
  mkdir -p ${dir}
  magick apps/%{name}-sdl3/res/%{name}.png -filter Lanczos -resize ${res}x${res} \
    ${dir}/%{appname}.png
done

mkdir -p %{buildroot}%{_metainfodir}
install -pm 0644 apps/%{name}-sdl3/res/%{appname}.xml \
  %{buildroot}%{_metainfodir}/%{appname}.metainfo.xml


%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appname}.desktop
appstream-util validate-relax --nonet \
  %{buildroot}%{_metainfodir}/%{appname}.metainfo.xml


%files
%license LICENSE* vendor/LICENSE.*
%doc README.md
%{_bindir}/%{name}
%{_bindir}/ymdasm
%{_datadir}/applications/%{appname}.desktop
%{_datadir}/icons/hicolor/*/apps/*.png
%{_metainfodir}/%{appname}.metainfo.xml


%changelog
* Sun Oct 18 2026 Phantom X <megaphantomx at hotmail dot com> - 0.4.0-1.20261017git25cd2c2
- 0.4.0

* Fri Apr 24 2026 Phantom X <megaphantomx at hotmail dot com> - 0.3.1-0.1.20260424gitb927996
- 0.3.0

* Sun Jan 11 2026 Phantom X <megaphantomx at hotmail dot com> - 0.2.1-1.20260110gita20ea6c
- 0.2.1

* Mon Aug 11 2025 Phantom X <megaphantomx at hotmail dot com> - 0.1.7-1
- 0.1.7

* Mon Jul 21 2025 Phantom X <megaphantomx at hotmail dot com> - 0.1.6-1
- 0.1.6

* Mon Jun 30 2025 Phantom X <megaphantomx at hotmail dot com> - 0.1.6-0.1.20250630gitc9879e4
- 0.1.6 snapshot

* Sun May 25 2025 Phantom X <megaphantomx at hotmail dot com> - 0.1.4-0.1.20250524gitafb7a0e
- Initial spec
