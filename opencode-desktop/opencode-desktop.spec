# DO NOT DISTRIBUTE PACKAGED RPMS FROM THIS

%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true

%ifarch aarch64
%global parch arm64
%else
%global parch %{_arch}
%endif

%global vc_url  https://github.com/anomalyco/opencode
%global vc_id   ee368d2ab04b89f0eeb691a0e69c9a195893aa19

%global binname opencode
%global appname ai.opencode.desktop

Name:           opencode-desktop
Version:        2.7.0
Release:        1%{?dist}
Summary:        Open source coding agent

License:        MIT
URL:            https://opencode.ai

Source0:        %{vc_url}/releases/download/v%{version}/%{name}-linux-%{_arch}.rpm#/%{name}-%{version}-%{parch}.rpm
Source1:        %{vc_url}/raw/%{vc_id}/README.md

ExclusiveArch:  x86_64 aarch64

BuildRequires:  desktop-file-utils
Requires:       hicolor-icon-theme
Requires:       %{binname}-cli = %{?epoch:%{epoch}:}%{version}-%{release}


%description
%{Summary}.

%package -n %{binname}-cli
Summary:        Opencode CLI utility

%description -n %{binname}-cli
Opencode CLI utility.


%prep
%autosetup -c -T
rpm2cpio %{S:0} | cpio -imdv

cp -p %{S:1} .

# This is portuguese 
rename br pt usr/share/opencode/i18n/br.*


%build


%install
mkdir -p %{buildroot}%{_bindir}
install -pm0755 usr/bin/%{binname} %{buildroot}%{_bindir}/%{binname}
install -pm0755 usr/share/%{binname}/%{binname}-cli %{buildroot}%{_bindir}/%{binname}-cli

mkdir -p %{buildroot}%{_datadir}/%{binname}/i18n
install -pm0644 usr/share/%{binname}/i18n/*.{spans,txt} %{buildroot}%{_datadir}/%{binname}/i18n/

install -pm0644 usr/share/%{binname}/%{binname}-cli.version %{buildroot}%{_datadir}/%{binname}/

mkdir -p %{buildroot}%{_datadir}/applications
desktop-file-install \
  --dir %{buildroot}%{_datadir}/applications \
  --set-key=Exec \
  --set-value="%{binname} %u" \
  usr/share/applications/%{name}.desktop

desktop-file-install \
  --dir %{buildroot}%{_datadir}/applications \
  --set-key=Exec \
  --set-value="%{binname} %u" \
  usr/share/applications/%{appname}.desktop

for res in 16 22 24 32 48 64 128 256 512 ;do
  dir=%{buildroot}%{_datadir}/icons/hicolor/${res}x${res}/apps
  mkdir -p ${dir}
  install -pm0644 usr/share/icons/hicolor/${res}x${res}/apps/%{binname}.png \
     ${dir}/%{binname}.png
done

rm -f %{name}.lang.temp
for langpack in $(ls %{buildroot}%{_datadir}/%{binname}/i18n/*.txt); do
  language_file=$(basename $langpack)
  language=$(basename $language_file .txt | cut -d '_' -f 1 | sed -e 's/-/_/g')
  case $language in
    ca*|de*|es*|ja*|sr*)
      language=$(echo $language | cut -d '_' -f 1)
      ;;
  esac
  echo "%%lang($language) %{_datadir}/%{binname}/i18n/${language_file}" >> %{name}.lang.temp
  echo "%%lang($language) %{_datadir}/%{binname}/i18n/${language}.spans" >> %{name}.lang.temp
done
grep -v -E 'en_US|lang\(en\)' %{name}.lang.temp > %{name}.lang


%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appname}.desktop


%files -f %{name}.lang
%license usr/share/doc/opencode/*
%doc README.md
%{_bindir}/%{binname}
%dir %{_datadir}/%{binname}/i18n
%{_datadir}/applications/%{name}.desktop
%{_datadir}/applications/%{appname}.desktop
%{_datadir}/icons/hicolor/*/apps/*.*

%files -n %{binname}-cli
%license usr/share/doc/opencode/*
%{_bindir}/%{binname}-cli
%dir %{_datadir}/%{binname}
%{_datadir}/%{binname}/%{binname}-cli.version 


%changelog
* Wed Dec 30 2026 - 2.7.0-1
- 2.7.0

* Thu Nov 05 2026 - 2.2.5-1
- Initial spec
