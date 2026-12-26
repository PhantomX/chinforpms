%global commit a68c2574424a06f2058936b3e9aaca0c6cc655d3
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global date 20261209
%bcond snapshot 1

%global commit1 800f5422ac9d9e0ad59cd860a2ef3a679588acb4
%global shortcommit1 %(c=%{commit1}; echo ${c:0:7})
%global srcname1 googletest

%global commit2 aab6948fa863bc1cbe5d0850bc46b9ef02ed4c1a
%global shortcommit2 %(c=%{commit2}; echo ${c:0:7})
%global srcname2 sanitizers-cmake

%global commit3 e5e0b0ba8b02f1d017ee2f3e2ec47c33da865131
%global shortcommit3 %(c=%{commit3}; echo ${c:0:7})
%global srcname3 cubeb-pulse-rs

%if %{with snapshot}
%global dist .%{date}git%{shortcommit}%{?dist}
%endif

# prevent library files from being installed
%global cargo_install_lib 0

# Use vendor tarball
%bcond vendor 1

%global cubeb_pulse_rs_ver 0.5.0
%global vendor_hash c023a33d7d809c63fc0ee424d4dbb04c
%global vendor_pkg %{srcname3}-%{cubeb_pulse_rs_ver}-vendor.tar.xz

Name:           cubeb
Version:        0.2
Release:        61%{?dist}
Summary:        Cross platform audio library

License:        ISC
URL:            https://github.com/mozilla/cubeb

%if %{with snapshot}
Source0:        %{url}/archive/%{commit}/%{name}-%{shortcommit}.tar.gz
%else
Source0:        %{url}/archive/%{name}-%{version}.tar.gz
%endif
Source1:        https://github.com/google/%{srcname1}/archive/%{commit1}/%{srcname1}-%{shortcommit1}.tar.gz
Source2:        https://github.com/arsenm/%{srcname2}/archive/%{commit2}/%{srcname2}-%{shortcommit2}.tar.gz
Source3:        https://github.com/mozilla/%{srcname3}/archive/%{commit3}/%{srcname3}-%{shortcommit3}.tar.gz
%if %{with vendor}
# cargo vendor --versioned-dirs && tar --numeric-owner -cvJf ../%%{vendor_pkg} vendor/
Source30:       https://copr-dist-git.fedorainfracloud.org/repo/pkgs/phantomx/chinforpms/%{name}/%{vendor_pkg}/%{vendor_hash}/%{vendor_pkg}
%endif

Patch10:        0001-rust-disable-ExternalProject.patch

BuildRequires:  cargo-rpm-macros >= 26
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  rust-packaging
BuildRequires:  doxygen
BuildRequires:  graphviz
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(jack)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(speexdsp)

Requires:       pulseaudio-libs%{?_isa}

Provides:       bundled(cubeb-pulse-rs) = %{cubeb_pulse_rs_ver}

%if %{with vendor}
# for i in * ;do echo "Provides:       bundled(crate(${i%%-*})) = ${i##*-}";done
Provides:       bundled(crate(bitflags)) = 1.3.2
Provides:       bundled(crate(bitflags)) = 2.9.1
Provides:       bundled(crate(cache-padded)) = 1.3.0
Provides:       bundled(crate(cc)) = 1.2.30
Provides:       bundled(crate(cmake)) = 0.1.54
Provides:       bundled(crate(cubeb-backend)) = 0.34.1
Provides:       bundled(crate(cubeb-core)) = 0.34.1
Provides:       bundled(crate(cubeb-sys)) = 0.34.1
Provides:       bundled(crate(libc)) = 0.2.174
Provides:       bundled(crate(pkg-config)) = 0.3.32
Provides:       bundled(crate(ringbuf)) = 0.2.8
Provides:       bundled(crate(semver)) = 1.0.26
Provides:       bundled(crate(shlex)) = 1.3.0
%endif


%description
%{summary}.


%package devel
Summary:        %{summary} development files
Requires:       %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description devel
The %{name}-devel package contains the development files libraries needed for
development against %{name} libraries.


%prep
%autosetup %{?with_snapshot:-n %{name}-%{commit}} -p1

tar -xf %{S:1} -C %{srcname1} --strip-components 1
tar -xf %{S:2} -C cmake/%{srcname2} --strip-components 1
tar -xf %{S:3} -C src/%{srcname3} --strip-components 1

rm -rf src/android
rm -rf subprojects/speex

sed -i -e "/^\[!/d" -e "/INSTALL.md/d" README.md

sed -e '/TYPE DOC/d' -i CMakeLists.txt

%if %{with vendor}
pushd src/cubeb-pulse-rs
tar -xf %{S:30}
%cargo_prep -v vendor
popd
%else
%cargo_prep
pushd src/cubeb-pulse-rs
%generate_buildrequires
%cargo_generate_buildrequires -f gecko-in-tree,pulse-dlopen
popd
%endif


%build
pushd src/cubeb-pulse-rs
%cargo_build -f gecko-in-tree,pulse-dlopen
popd

%cmake \
  -DCMAKE_BUILD_TYPE:STRING="Release" \
  -DBUILD_TESTS:BOOL=OFF \
  -DUSE_PULSE:BOOL=ON \
  -DBUILD_RUST_LIBS:BOOL=ON \
  -DUSE_PULSE_RUST:BOOL=ON \
  -DUSE_ALSA:BOOL=ON \
  -DUSE_JACK:BOOL=ON \
  -DUSE_SNDIO:BOOL=OFF \
  -DUSE_OPENSL:BOOL=OFF \
  -DUSE_KAI:BOOL=OFF \
%{nil}

%cmake_build


%install
%cmake_install


%files
%license LICENSE
%doc AUTHORS README.md
%{_libdir}/*.so.*

%files devel
%license LICENSE
%doc %{_vpath_builddir}/docs/html/
%{_bindir}/%{name}-test
%{_includedir}/%{name}/
%{_libdir}/*.so
%{_libdir}/cmake/%{name}/
%{_libdir}/pkgconfig/lib%{name}.pc


%changelog
* Fri Dec 25 2026 Phantom X <megaphantomx at hotmail dot com> - 0.2-61.20261209gita68c257
- Enable rust bindings

* Sun Aug 07 2022 Phantom X <megaphantomx at hotmail dot com> - 0.2-35.20220721gitdc511c6
- Add cubeb_get_backend_names patch

* Thu Aug 04 2022 Phantom X <megaphantomx at hotmail dot com> - 0.2-34.20220721gitdc511c6
- Bump

* Mon Jul 04 2022 Phantom X <megaphantomx at hotmail dot com> - 0.2-33.20220629git6f79fd7
- Update

* Thu Jun 23 2022 Phantom X <megaphantomx at hotmail dot com> - 0.2-32.20220623git744d638
- Bump
- Remove jack-audio-connection-kit BR

* Tue Apr 26 2022 Phantom X <megaphantomx at hotmail dot com> - 0.2-31.20220413git708f52c
- Update

* Tue Mar 29 2022 Phantom X <megaphantomx at hotmail dot com> - 0.2-30.20220325gitd97fea4
- Bump

* Wed Mar 16 2022 Phantom X <megaphantomx at hotmail dot com> - 0.2-29.20220308git6e5b9fe
- Fix speex detection

* Wed Mar 02 2022 Phantom X <megaphantomx at hotmail dot com> - 0.2-28.20220228git3a04ed2
- Update

* Sun Dec 12 2021 Phantom X <megaphantomx at hotmail dot com> - 0.2-27.20211207git773f16b
- Last snapshot

* Mon Nov 08 2021 Phantom X <megaphantomx at hotmail dot com> - 0.2-26.20211105git5d93d2d
- Bump

* Wed Jul 14 2021 Phantom X <megaphantomx at hotmail dot com> - 0.2-25.20210713gitb2f60c9
- Update

* Sun Feb 28 2021 Phantom X <megaphantomx at hotmail dot com> - 0.2-24.20210217git8942382
- New snapshot

* Thu Feb 04 2021 Phantom X <megaphantomx at hotmail dot com> - 0.2-23.20210122git8d53747
- Bump

* Mon Dec 14 2020 Phantom X <megaphantomx at hotmail dot com> - 0.2-22.20201209git860bf2b
- Update

* Sat Nov 28 2020 Phantom X <megaphantomx at hotmail dot com> - 0.2-21.20201116gitdf5fe42
- Bump

* Fri Nov 06 2020 Phantom X <megaphantomx at hotmail dot com> - 0.2-20.20201103git4e851e9
- New snapshot

* Thu Oct 22 2020 Phantom X <megaphantomx at hotmail dot com> - 0.2-19.20201020git1d66483
- Update

* Thu Sep 24 2020 Phantom X <megaphantomx at hotmail dot com> - 0.2-18.20200922git1358724
- Bump

* Sun Sep 13 2020 Phantom X <megaphantomx at hotmail dot com> - 0.2-17.20200913gitf39ce8a
- New snapshot

* Sat Sep 05 2020 Phantom X <megaphantomx at hotmail dot com> - 0.2-16.20200826git98253b2
- Bump

* Sun Jul 05 2020 Phantom X <megaphantomx at hotmail dot com> - 0.2-15.20200703gitea39471
- New snapshot

* Fri Jun 19 2020 Phantom X <megaphantomx at hotmail dot com> - 0.2-14.20200610gite2ffb10
- Bump

* Sat May 30 2020 Phantom X <megaphantomx at bol dot com dot br> - 0.2-13.20200529gitd5b033d
- New snapshot

* Wed Apr 15 2020 Phantom X <megaphantomx at bol dot com dot br> - 0.2-12.20200409git9caa5b1
- Bump

* Wed Mar 18 2020 Phantom X <megaphantomx at bol dot com dot br> - 0.2-11.20200228git6e7e765
- New snapshot

* Wed Feb 26 2020 Phantom X <megaphantomx at bol dot com dot br> - 0.2-10.20200212git8fd6845
- Bump

* Sat Feb 01 2020 Phantom X <megaphantomx at bol dot com dot br> - 0.2-9.20200130git2b79f19
- New snapshot

* Sun Dec 22 2019 Phantom X <megaphantomx at bol dot com dot br> - 0.2-8.20191212gitaa63601
- New snapshot

* Sun Nov 03 2019 Phantom X <megaphantomx at bol dot com dot br> - 0.2-7.20191022git1e407d4
- New snapshot

* Wed Sep 18 2019 Phantom X <megaphantomx at bol dot com dot br> - 0.2-6.20190916git9eb4c89
- New snapshot

* Sun Sep 15 2019 Phantom X <megaphantomx at bol dot com dot br> - 0.2-5.20190909git7977798
- New snapshot

* Tue Jul 30 2019 Phantom X <megaphantomx at bol dot com dot br> - 0.2-4.20190718git0b5b52d
- New snapshot

* Tue Jul 02 2019 Phantom X <megaphantomx at bol dot com dot br> - 0.2-3.20190601git0d1d9d8
- New snapshot

* Thu May 30 2019 Phantom X <megaphantomx at bol dot com dot br> - 0.2-2.20190516gitb9e2c50
- New snapshot

* Fri Apr 19 2019 Phantom X <megaphantomx at bol dot com dot br> - 0.2-2.20190416git241e3c7
- Initial spec
