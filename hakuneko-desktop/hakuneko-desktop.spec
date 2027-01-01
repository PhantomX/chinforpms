%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true

%ifarch x86_64
%global parch x64
%endif

%global real_name hakuneko
%global vc_date 260903T1833
%global vc_url https://github.com/manga-download/haruneko
%global vc_id 75349a2e07e369335c959bf9cbd91670882ca9c1

Name:           %{real_name}-desktop
Version:        44.1.1
Release:        1%{?dist}
Summary:        Manga Downloader

License:        Unlicense AND MIT
URL:            https://hakuneko.download

Source0:        %{vc_url}/releases/download/%{vc_date}/%{real_name}-electron-v%{version}-linux-%{parch}.snap
Source1:        %{vc_url}/raw/master/UNLICENSE
%{lua:
  local sizes = {16, 24, 32, 48, 64, 96, 128, 256}
  local url = rpm.expand("%{vc_url}/raw/%{vc_id}/redist/rpm/usr/share/icons/hicolor")
  local name = rpm.expand("%{name}")
  for i, size in ipairs(sizes) do
    local idx = i + 1
    print(string.format("Source%d: %s/%dx%d/apps/%s.png#/%s-%d.png\n", idx, url, size, size, name, name, size))
  end
}

ExclusiveArch:  x86_64

BuildRequires:  chrpath
BuildRequires:  desktop-file-utils
Requires:       libdbusmenu%{?_isa}
Requires:       hicolor-icon-theme

%global __provides_exclude_from ^%{_libdir}/%{name}/.*
%global __requires_exclude_from ^%{_libdir}/%{name}/resources/.*

%global __requires_exclude ^libffmpeg\\.so.*$
%global __requires_exclude %__requires_exclude|^libvk_swiftshader\\.so.*$


%description
HakuNeko allows you to download manga images from some selected online
manga reader websites.

%prep
%setup -c -T
unsquashfs -n -d %{name} %{S:0}

cp %{S:1} .
mv %{name}/LICENSE LICENSE.electron

pushd %{name}
mv %{real_name}-electron %{name}

rm -rf %{name}-source gpu* meta snap usr libvulkan.so*

find . -type f | xargs chmod -x
find . -name '*.so*' | xargs chmod +x
chmod +x %{name} chrome_crashpad_handler chrome-sandbox

chrpath -d %{name}
chrpath -k -d *.so
popd

cat > %{name}.wrapper <<'EORF'
#!/usr/bin/bash
APP_NAME=%{name}
APP_PATH="%{_libdir}/%{name}"

XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-${HOME}/.config}"
APP_USER_FLAGS_FILE="${XDG_CONFIG_HOME}/${APP_NAME}-userflags.conf"
APP_USER_FLAGS=()
if [[ -r "${APP_USER_FLAGS_FILE}" ]]; then
  args=()
  while IFS= read -r param || [[ -n "${param}" ]]; do
    [[ "${param}" =~ ^[[:space:]]*(#|$) ]] && continue
    line="${param//;/}"
    eval "args=(${param})"
    APP_USER_FLAGS+=("${args[@]}")
  done < "${APP_USER_FLAGS_FILE}"
  unset args
  unset param
else
  if [ -w "${XDG_CONFIG_HOME}" ] ; then
    cat > "${APP_USER_FLAGS_FILE}" <<'EOF'
# %{name} user flags (One parameter per line)
# --proxy-server="socks5://proxy:port"
EOF
  fi
fi

LD_LIBRARY_PATH="${APP_PATH}${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export LD_LIBRARY_PATH
exec "${APP_PATH}/${APP_NAME}" "${APP_USER_FLAGS[@]}" "$@"
EORF

cat > %{name}.desktop <<'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=HakuNeko Desktop
GenericName=Manga Downloader
Exec=%{name}
Icon=%{name}
Categories=Network;FileTransfer;
EOF

%build

%install
mkdir -p %{buildroot}%{_bindir}
install -pm0755 %{name}.wrapper %{buildroot}%{_bindir}/%{name}

mkdir -p %{buildroot}%{_libdir}/%{name}
cp -rp %{name}/{%{name},chrome-sandbox,chrome_crashpad_handler,locales,resources,version,*.{bin,dat,json,pak,so}} \
  %{buildroot}%{_libdir}/%{name}/

mkdir -p %{buildroot}%{_datadir}/applications
desktop-file-install \
  --dir %{buildroot}%{_datadir}/applications \
  %{name}.desktop

for res in 16 24 32 48 64 96 128 256 ;do
  dir=%{buildroot}%{_datadir}/icons/hicolor/${res}x${res}/apps
  mkdir -p ${dir}
  install -pm0644 %{_sourcedir}/%{name}-${res}.png \
    ${dir}/%{name}.png
done

rm -f %{name}.lang.temp
for langpack in $(ls %{buildroot}%{_libdir}/%{name}/locales/*.pak); do
  language_file=$(basename $langpack)
  language=$(basename $language_file .pak | cut -d '_' -f 1 | sed -e 's/-/_/g')
  case $language in
    ca*|de*|es*|ja*|sr*)
      language=$(echo $language | cut -d '_' -f 1)
      ;;
  esac
  echo "%%lang($language) %{_libdir}/%{name}/locales/$language_file" >> %{name}.lang.temp
done
grep -v 'en_US' %{name}.lang.temp > %{name}.lang


%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop


%files -f %{name}.lang
%license UNLICENSE LICENSE.electron %{name}/LICENSES.*.html
%{_bindir}/%{name}
%{_libdir}/%{name}/%{name}
%{_libdir}/%{name}/chrome_crashpad_handler
%{_libdir}/%{name}/*.bin
%{_libdir}/%{name}/*.dat
%{_libdir}/%{name}/*.json
%{_libdir}/%{name}/*.pak
%{_libdir}/%{name}/*.so
%{_libdir}/%{name}/version
%attr(4711,root,root) %{_libdir}/%{name}/chrome-sandbox
%dir %{_libdir}/%{name}/locales
%{_libdir}/%{name}/locales/en-US*.pak
%{_libdir}/%{name}/resources
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*/apps/*.png


%changelog
* Fri Nov 20 2026 Phantom X <megaphantomx at hotmail dot com> - 44.1.1-1
- 44.1.1

* Wed Dec  2 2020 Phantom X <megaphantomx at hotmail dot com> - 6.1.7-2
- Fix gpu acceleration

* Mon Jan 20 2020 Phantom X <megaphantomx at bol dot com dot br> - 6.1.7-1
- 6.1.7

* Wed Oct 30 2019 Phantom X <megaphantomx at bol dot com dot br> - 5.0.8-1
- 5.0.8

* Tue Jul 23 2019 Phantom X <megaphantomx at bol dot com dot br> - 5.0.6-1
- 5.0.6 testing

* Sun Aug 12 2018 Phantom X <megaphantomx at bol dot com dot br> - 0.4.0-2
- New source
- Add missing locales directory

* Sun Aug 12 2018 Phantom X <megaphantomx at bol dot com dot br> - 0.4.0-1
- 0.4.0

* Wed Mar 21 2018 Phantom X <megaphantomx at bol dot com dot br> - 0.3.1-1
- 0.3.1

* Sat Mar 03 2018 Phantom X <megaphantomx at bol dot com dot br> - 0.3.0-1
- 0.3.0

* Fri Feb 02 2018 Phantom X <megaphantomx at bol dot com dot br> - 0.2.0-1
- 0.2.0

* Fri Nov 24 2017 Phantom X <megaphantomx at bol dot com dot br> - 0.1.0-1
- 0.1.0

* Sat Oct 14 2017 Phantom X <megaphantomx at bol dot com dot br> - 0.0.32-1
- Fist spec
