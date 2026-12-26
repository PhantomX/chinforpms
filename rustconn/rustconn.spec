# prevent library files from being installed
%global cargo_install_lib 0

# Use vendor tarball
%bcond vendor 1

%global vendor_hash a2be7f8c076cc41bcd89548c1bdb7610
%global vendor_pkg %{name}-%{version}-vendor.tar.xz

%global pkgname RustConn
%global appname io.github.totoshko88.%{pkgname}

Name:           rustconn
Version:        0.29.3
Release:        1%{?dist}
Summary:        Modern connection manager for SSH, RDP, VNC, SPICE and more

License:        GPL-3.0-or-later
URL:            https://github.com/totoshko88/%{pkgname}

Source0:        %{url}/archive/v%{version}/%{pkgname}-%{version}.tar.gz

%if %{with vendor}
# cargo vendor-filterer --versioned-dirs --platform=x86_64-unknown-linux-gnu && tar --numeric-owner -cvJf ../%%{name}-%%{version}-vendor.tar.xz vendor/
Source1:        https://copr-dist-git.fedorainfracloud.org/repo/pkgs/phantomx/chinforpms/%{name}/%{vendor_pkg}/%{vendor_hash}/%{vendor_pkg}
%endif
%dnl Source10:       %{name}-%{version}-vendor-config.toml

ExclusiveArch:  x86_64

BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  cargo-rpm-macros >= 26
BuildRequires:  rust-packaging
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  gettext-devel
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(vte-2.91-gtk4)
BuildRequires:  pkgconfig(javascriptcoregtk-6.0)
BuildRequires:  pkgconfig(webkitgtk-6.0)

Requires:       openssh-clients%{?_isa}

Requires:       hicolor-icon-theme

Recommends:     freerdp
Recommends:     tigervnc
Recommends:     virt-viewer
Recommends:     picocom
Recommends:     kubectl
Recommends:     openh264-libs%{?_isa}


%if %{with vendor}
# for i in * ;do echo "Provides:       bundled(crate(${i%%-*})) = ${i##*-}";done
Provides:       bundled(crate(adler2)) = 2.0.1
Provides:       bundled(crate(aead)) = 0.6.1
Provides:       bundled(crate(aes)) = 0.8.4
Provides:       bundled(crate(aes)) = 0.9.4
Provides:       bundled(crate(aes-gcm)) = 0.11.1
Provides:       bundled(crate(aes-kw)) = 0.3.1
Provides:       bundled(crate(aho-corasick)) = 1.1.5
Provides:       bundled(crate(alloca)) = 0.4.0
Provides:       bundled(crate(alsa)) = 0.11.0
Provides:       bundled(crate(alsa-sys)) = 0.4.0
Provides:       bundled(crate(android_system_properties)) = 0.1.7
Provides:       bundled(crate(anes)) = 0.1.6
Provides:       bundled(crate(anstream)) = 1.0.1
Provides:       bundled(crate(anstyle)) = 1.0.15
Provides:       bundled(crate(anstyle-parse)) = 1.0.1
Provides:       bundled(crate(anstyle-query)) = 1.1.6
Provides:       bundled(crate(anstyle-wincon)) = 3.0.12
Provides:       bundled(crate(ar)) = 0.9.0
Provides:       bundled(crate(arc-swap)) = 1.9.5
Provides:       bundled(crate(argon2)) = 0.6.0
Provides:       bundled(crate(arrayref)) = 0.3.9
Provides:       bundled(crate(arrayvec)) = 0.7.9
Provides:       bundled(crate(ashpd)) = 0.14.3
Provides:       bundled(crate(asn1-rs)) = 0.7.2
Provides:       bundled(crate(asn1-rs-derive)) = 0.6.0
Provides:       bundled(crate(asn1-rs-impl)) = 0.2.0
Provides:       bundled(crate(async-broadcast)) = 0.7.2
Provides:       bundled(crate(async-channel)) = 2.5.0
Provides:       bundled(crate(async-dnssd)) = 0.5.1
Provides:       bundled(crate(async_io_stream)) = 0.3.3
Provides:       bundled(crate(async-recursion)) = 1.2.0
Provides:       bundled(crate(async-trait)) = 0.1.92
Provides:       bundled(crate(atomic-polyfill)) = 1.0.3
Provides:       bundled(crate(atomic-waker)) = 1.1.2
Provides:       bundled(crate(autocfg)) = 1.5.2
Provides:       bundled(crate(aws-lc-rs)) = 1.20.0
Provides:       bundled(crate(aws-lc-sys)) = 0.48.0
Provides:       bundled(crate(base16ct)) = 1.0.0
Provides:       bundled(crate(base64)) = 0.22.1
Provides:       bundled(crate(base64)) = 0.23.1
Provides:       bundled(crate(base64ct)) = 1.8.3
Provides:       bundled(crate(bit_field)) = 0.10.4
Provides:       bundled(crate(bitflags)) = 1.3.2
Provides:       bundled(crate(bitflags)) = 2.13.2
Provides:       bundled(crate(bit-set)) = 0.11.1
Provides:       bundled(crate(bit-vec)) = 0.10.2
Provides:       bundled(crate(bit-vec)) = 0.9.1
Provides:       bundled(crate(bitvec)) = 1.1.1
Provides:       bundled(crate(blake2)) = 0.11.0
Provides:       bundled(crate(block)) = 0.1.6
Provides:       bundled(crate(block2)) = 0.6.2
Provides:       bundled(crate(block-buffer)) = 0.10.4
Provides:       bundled(crate(block-buffer)) = 0.12.3
Provides:       bundled(crate(block-padding)) = 0.4.2
Provides:       bundled(crate(blowfish)) = 0.10.0
Provides:       bundled(crate(borsh)) = 1.9.0
Provides:       bundled(crate(borsh-derive)) = 1.9.0
Provides:       bundled(crate(bumpalo)) = 3.20.4
Provides:       bundled(crate(bytemuck)) = 1.25.2
Provides:       bundled(crate(bytemuck_derive)) = 1.12.1
Provides:       bundled(crate(byteorder)) = 1.5.1
Provides:       bundled(crate(byteorder-lite)) = 0.1.0
Provides:       bundled(crate(bytes)) = 1.12.2
Provides:       bundled(crate(bzip2)) = 0.6.1
Provides:       bundled(crate(cairo-rs)) = 0.22.11
Provides:       bundled(crate(cairo-sys-rs)) = 0.22.9
Provides:       bundled(crate(cast)) = 0.3.0
Provides:       bundled(crate(cbc)) = 0.2.1
Provides:       bundled(crate(cc)) = 1.15.0
Provides:       bundled(crate(cfg_aliases)) = 0.2.2
Provides:       bundled(crate(cfg-expr)) = 0.20.11
Provides:       bundled(crate(cfg-if)) = 1.0.5
Provides:       bundled(crate(chacha20)) = 0.10.2
Provides:       bundled(crate(chrono)) = 0.4.46
Provides:       bundled(crate(ciborium)) = 0.2.2
Provides:       bundled(crate(ciborium-io)) = 0.2.2
Provides:       bundled(crate(ciborium-ll)) = 0.2.2
Provides:       bundled(crate(cipher)) = 0.4.4
Provides:       bundled(crate(cipher)) = 0.5.3
Provides:       bundled(crate(clap)) = 4.6.10
Provides:       bundled(crate(clap_builder)) = 4.6.10
Provides:       bundled(crate(clap_complete)) = 4.6.12
Provides:       bundled(crate(clap_derive)) = 4.6.9
Provides:       bundled(crate(clap_lex)) = 1.1.2
Provides:       bundled(crate(clap_mangen)) = 0.3.4
Provides:       bundled(crate(cmake)) = 0.1.58
Provides:       bundled(crate(cmov)) = 0.5.4
Provides:       bundled(crate(colorchoice)) = 1.0.6
Provides:       bundled(crate(color_quant)) = 1.1.0
Provides:       bundled(crate(concurrent-queue)) = 2.5.0
Provides:       bundled(crate(constant_time_eq)) = 0.6.2
Provides:       bundled(crate(const-oid)) = 0.10.3
Provides:       bundled(crate(coreaudio-rs)) = 0.14.2
Provides:       bundled(crate(core_detect)) = 1.0.0
Provides:       bundled(crate(core-foundation)) = 0.10.1
Provides:       bundled(crate(core-foundation-sys)) = 0.8.7
Provides:       bundled(crate(cpal)) = 0.18.2
Provides:       bundled(crate(cpubits)) = 0.1.1
Provides:       bundled(crate(cpufeatures)) = 0.2.17
Provides:       bundled(crate(cpufeatures)) = 0.3.2
Provides:       bundled(crate(crc32fast)) = 1.5.6
Provides:       bundled(crate(criterion)) = 0.8.2
Provides:       bundled(crate(criterion-plot)) = 0.8.2
Provides:       bundled(crate(critical-section)) = 1.2.0
Provides:       bundled(crate(crossbeam-channel)) = 0.5.17
Provides:       bundled(crate(crossbeam-deque)) = 0.8.8
Provides:       bundled(crate(crossbeam-epoch)) = 0.9.21
Provides:       bundled(crate(crossbeam-queue)) = 0.3.14
Provides:       bundled(crate(crossbeam-utils)) = 0.8.23
Provides:       bundled(crate(crunchy)) = 0.2.4
Provides:       bundled(crate(crypto-bigint)) = 0.7.12
Provides:       bundled(crate(crypto-common)) = 0.1.7
Provides:       bundled(crate(crypto-common)) = 0.2.2
Provides:       bundled(crate(cryptoki)) = 0.12.1
Provides:       bundled(crate(cryptoki-sys)) = 0.5.0
Provides:       bundled(crate(crypto-mac)) = 0.11.0
Provides:       bundled(crate(crypto-primes)) = 0.7.2
Provides:       bundled(crate(csv)) = 1.4.0
Provides:       bundled(crate(csv-core)) = 0.1.13
Provides:       bundled(crate(ctr)) = 0.10.1
Provides:       bundled(crate(ctutils)) = 0.4.9
Provides:       bundled(crate(curve25519-dalek)) = 5.1.0
Provides:       bundled(crate(curve25519-dalek-derive)) = 0.1.1
Provides:       bundled(crate(dasp_sample)) = 0.11.0
Provides:       bundled(crate(data-encoding)) = 2.11.1
Provides:       bundled(crate(data-url)) = 0.3.2
Provides:       bundled(crate(deflate64)) = 0.1.12
Provides:       bundled(crate(der)) = 0.8.3
Provides:       bundled(crate(deranged)) = 0.5.9
Provides:       bundled(crate(der_derive)) = 0.8.0
Provides:       bundled(crate(der-parser)) = 10.0.0
Provides:       bundled(crate(des)) = 0.9.0
Provides:       bundled(crate(deunicode)) = 1.6.2
Provides:       bundled(crate(digest)) = 0.10.7
Provides:       bundled(crate(digest)) = 0.11.3
Provides:       bundled(crate(dirs)) = 6.0.0
Provides:       bundled(crate(dirs)) = 7.0.0
Provides:       bundled(crate(dirs-sys)) = 0.5.0
Provides:       bundled(crate(dispatch2)) = 0.3.1
Provides:       bundled(crate(displaydoc)) = 0.2.7
Provides:       bundled(crate(dpi)) = 0.1.2
Provides:       bundled(crate(dunce)) = 1.0.5
Provides:       bundled(crate(ecdsa)) = 0.17.1
Provides:       bundled(crate(ed25519)) = 3.0.0
Provides:       bundled(crate(ed25519-dalek)) = 3.0.0
Provides:       bundled(crate(either)) = 1.19.0
Provides:       bundled(crate(elliptic-curve)) = 0.14.3
Provides:       bundled(crate(endi)) = 1.1.1
Provides:       bundled(crate(enumflags2)) = 0.7.12
Provides:       bundled(crate(enumflags2_derive)) = 0.7.12
Provides:       bundled(crate(equivalent)) = 1.0.3
Provides:       bundled(crate(errno)) = 0.3.15
Provides:       bundled(crate(euclid)) = 0.22.14
Provides:       bundled(crate(event-listener)) = 5.4.2
Provides:       bundled(crate(event-listener-strategy)) = 0.5.4
Provides:       bundled(crate(fastrand)) = 2.5.0
Provides:       bundled(crate(fdeflate)) = 0.3.7
Provides:       bundled(crate(fearless_simd)) = 1.4.0
Provides:       bundled(crate(ff)) = 0.14.0
Provides:       bundled(crate(fiat-crypto)) = 0.3.0
Provides:       bundled(crate(field-offset)) = 0.3.7
Provides:       bundled(crate(filetime)) = 0.2.30
Provides:       bundled(crate(filtra)) = 0.1.1
Provides:       bundled(crate(filtra_core)) = 0.1.1
Provides:       bundled(crate(filtra_kernels)) = 0.1.1
Provides:       bundled(crate(filtra_types)) = 0.1.1
Provides:       bundled(crate(find-msvc-tools)) = 0.1.18
Provides:       bundled(crate(flagset)) = 0.4.7
Provides:       bundled(crate(flate2)) = 1.1.11
Provides:       bundled(crate(float-cmp)) = 0.9.0
Provides:       bundled(crate(fnv)) = 1.0.7
Provides:       bundled(crate(foldhash)) = 0.2.0
Provides:       bundled(crate(fontconfig-parser)) = 0.5.9
Provides:       bundled(crate(fontdb)) = 0.24.0
Provides:       bundled(crate(font-types)) = 0.12.7
Provides:       bundled(crate(foreign-types)) = 0.3.2
Provides:       bundled(crate(foreign-types-shared)) = 0.1.1
Provides:       bundled(crate(form_urlencoded)) = 1.2.3
Provides:       bundled(crate(funty)) = 2.0.0
Provides:       bundled(crate(futures)) = 0.3.34
Provides:       bundled(crate(futures-channel)) = 0.3.34
Provides:       bundled(crate(futures-core)) = 0.3.34
Provides:       bundled(crate(futures-executor)) = 0.3.34
Provides:       bundled(crate(futures-io)) = 0.3.34
Provides:       bundled(crate(futures-lite)) = 2.7.0
Provides:       bundled(crate(futures-macro)) = 0.3.34
Provides:       bundled(crate(futures-sink)) = 0.3.34
Provides:       bundled(crate(futures-task)) = 0.3.34
Provides:       bundled(crate(futures-util)) = 0.3.34
Provides:       bundled(crate(gdk4)) = 0.11.5
Provides:       bundled(crate(gdk4-sys)) = 0.11.5
Provides:       bundled(crate(gdk4-wayland)) = 0.11.5
Provides:       bundled(crate(gdk4-wayland-sys)) = 0.11.5
Provides:       bundled(crate(gdk-pixbuf)) = 0.22.11
Provides:       bundled(crate(gdk-pixbuf-sys)) = 0.22.9
Provides:       bundled(crate(generic-array)) = 0.14.7
Provides:       bundled(crate(getrandom)) = 0.2.17
Provides:       bundled(crate(getrandom)) = 0.3.4
Provides:       bundled(crate(getrandom)) = 0.4.4
Provides:       bundled(crate(gettext-rs)) = 0.9.0
Provides:       bundled(crate(gettext-sys)) = 0.27.1
Provides:       bundled(crate(ghash)) = 0.6.0
Provides:       bundled(crate(gif)) = 0.14.2
Provides:       bundled(crate(gio)) = 0.22.11
Provides:       bundled(crate(gio-sys)) = 0.22.11
Provides:       bundled(crate(glib)) = 0.22.11
Provides:       bundled(crate(glib-macros)) = 0.22.11
Provides:       bundled(crate(glib-sys)) = 0.22.11
Provides:       bundled(crate(glob)) = 0.3.4
Provides:       bundled(crate(gobject-sys)) = 0.22.9
Provides:       bundled(crate(graphene-rs)) = 0.22.8
Provides:       bundled(crate(graphene-sys)) = 0.22.9
Provides:       bundled(crate(group)) = 0.14.0
Provides:       bundled(crate(gsk4)) = 0.11.5
Provides:       bundled(crate(gsk4-sys)) = 0.11.5
Provides:       bundled(crate(gtk4)) = 0.11.5
Provides:       bundled(crate(gtk4-macros)) = 0.11.5
Provides:       bundled(crate(gtk4-sys)) = 0.11.5
Provides:       bundled(crate(h2)) = 0.4.21
Provides:       bundled(crate(half)) = 2.7.1
Provides:       bundled(crate(harfrust)) = 0.16.2
Provides:       bundled(crate(hash32)) = 0.2.1
Provides:       bundled(crate(hashbrown)) = 0.17.2
Provides:       bundled(crate(heapless)) = 0.7.17
Provides:       bundled(crate(heck)) = 0.5.0
Provides:       bundled(crate(hex)) = 0.4.3
Provides:       bundled(crate(hkdf)) = 0.13.0
Provides:       bundled(crate(hmac)) = 0.12.1
Provides:       bundled(crate(hmac)) = 0.13.0
Provides:       bundled(crate(hostname)) = 0.4.2
Provides:       bundled(crate(httlib-huffman)) = 0.3.4
Provides:       bundled(crate(http)) = 1.6.0
Provides:       bundled(crate(httparse)) = 1.10.1
Provides:       bundled(crate(http-body)) = 1.1.0
Provides:       bundled(crate(http-body-util)) = 0.1.5
Provides:       bundled(crate(hybrid-array)) = 0.4.16
Provides:       bundled(crate(hyper)) = 1.13.1
Provides:       bundled(crate(hyper-rustls)) = 0.27.11
Provides:       bundled(crate(hyper-tls)) = 0.6.0
Provides:       bundled(crate(hyper-util)) = 0.1.22
Provides:       bundled(crate(iana-time-zone)) = 0.1.65
Provides:       bundled(crate(iana-time-zone-haiku)) = 0.1.2
Provides:       bundled(crate(icu_collections)) = 2.4.0
Provides:       bundled(crate(icu_locale_core)) = 2.4.0
Provides:       bundled(crate(icu_normalizer)) = 2.4.0
Provides:       bundled(crate(icu_normalizer_data)) = 2.4.0
Provides:       bundled(crate(icu_properties)) = 2.4.0
Provides:       bundled(crate(icu_properties_data)) = 2.4.0
Provides:       bundled(crate(icu_provider)) = 2.4.0
Provides:       bundled(crate(idna)) = 1.1.0
Provides:       bundled(crate(idna_adapter)) = 1.2.2
Provides:       bundled(crate(imagesize)) = 0.15.0
Provides:       bundled(crate(image-webp)) = 0.2.5
Provides:       bundled(crate(indexmap)) = 2.15.0
Provides:       bundled(crate(inotify)) = 0.11.5
Provides:       bundled(crate(inotify-sys)) = 0.1.8
Provides:       bundled(crate(inout)) = 0.1.4
Provides:       bundled(crate(inout)) = 0.2.6
Provides:       bundled(crate(io-lifetimes)) = 2.0.4
Provides:       bundled(crate(ipnet)) = 2.12.3
Provides:       bundled(crate(ironrdp-async)) = 0.14.0
Provides:       bundled(crate(ironrdp-bulk)) = 0.2.0
Provides:       bundled(crate(ironrdp-cliprdr)) = 0.10.0
Provides:       bundled(crate(ironrdp-connector)) = 0.14.0
Provides:       bundled(crate(ironrdp-core)) = 0.3.1
Provides:       bundled(crate(ironrdp-displaycontrol)) = 0.12.0
Provides:       bundled(crate(ironrdp-dvc)) = 0.11.0
Provides:       bundled(crate(ironrdp-echo)) = 0.7.0
Provides:       bundled(crate(ironrdp-egfx)) = 0.6.0
Provides:       bundled(crate(ironrdp-error)) = 0.2.1
Provides:       bundled(crate(ironrdp-graphics)) = 0.12.0
Provides:       bundled(crate(ironrdp-input)) = 0.10.0
Provides:       bundled(crate(ironrdp-mstsgu)) = 0.1.2
Provides:       bundled(crate(ironrdp-pdu)) = 0.12.0
Provides:       bundled(crate(ironrdp-rdpdr)) = 0.10.0
Provides:       bundled(crate(ironrdp-rdpeai)) = 0.4.0
Provides:       bundled(crate(ironrdp-rdpei)) = 0.4.0
Provides:       bundled(crate(ironrdp-rdpsec)) = 0.1.0
Provides:       bundled(crate(ironrdp-rdpsnd)) = 0.12.0
Provides:       bundled(crate(ironrdp-session)) = 0.15.0
Provides:       bundled(crate(ironrdp-str)) = 0.2.2
Provides:       bundled(crate(ironrdp-svc)) = 0.11.0
Provides:       bundled(crate(ironrdp-tls)) = 0.3.2
Provides:       bundled(crate(ironrdp-tokio)) = 0.14.0
Provides:       bundled(crate(iso7816)) = 0.1.4
Provides:       bundled(crate(iso7816-tlv)) = 0.4.4
Provides:       bundled(crate(is_terminal_polyfill)) = 1.70.2
Provides:       bundled(crate(itertools)) = 0.13.0
Provides:       bundled(crate(itoa)) = 1.0.19
Provides:       bundled(crate(javascriptcore6)) = 0.6.0
Provides:       bundled(crate(javascriptcore6-sys)) = 0.6.0
Provides:       bundled(crate(jni)) = 0.22.5
Provides:       bundled(crate(jni-macros)) = 0.22.5
Provides:       bundled(crate(jni-sys)) = 0.3.1
Provides:       bundled(crate(jni-sys)) = 0.4.1
Provides:       bundled(crate(jni-sys-macros)) = 0.4.1
Provides:       bundled(crate(jobserver)) = 0.1.36
Provides:       bundled(crate(js-sys)) = 0.3.107
Provides:       bundled(crate(keccak)) = 0.2.4
Provides:       bundled(crate(keyboard-types)) = 0.8.3
Provides:       bundled(crate(kqueue)) = 1.2.1
Provides:       bundled(crate(kqueue-sys)) = 1.1.2
Provides:       bundled(crate(ksni)) = 0.3.9
Provides:       bundled(crate(kurbo)) = 0.13.2
Provides:       bundled(crate(lazy_static)) = 1.5.1
Provides:       bundled(crate(libadwaita)) = 0.9.2
Provides:       bundled(crate(libadwaita-sys)) = 0.9.2
Provides:       bundled(crate(libbz2-rs-sys)) = 0.2.8
Provides:       bundled(crate(libc)) = 0.2.192
Provides:       bundled(crate(libloading)) = 0.8.9
Provides:       bundled(crate(libm)) = 0.2.16
Provides:       bundled(crate(libredox)) = 0.1.25
Provides:       bundled(crate(libz-sys)) = 1.1.33
Provides:       bundled(crate(linux-raw-sys)) = 0.12.1
Provides:       bundled(crate(litemap)) = 0.8.3
Provides:       bundled(crate(locale_config)) = 0.3.0
Provides:       bundled(crate(lock_api)) = 0.4.14
Provides:       bundled(crate(log)) = 0.4.35
Provides:       bundled(crate(lru-slab)) = 0.1.3
Provides:       bundled(crate(lzma-rust2)) = 0.26.1
Provides:       bundled(crate(mach2)) = 0.6.0
Provides:       bundled(crate(malloc_buf)) = 0.0.6
Provides:       bundled(crate(matchers)) = 0.2.0
Provides:       bundled(crate(md4)) = 0.11.0
Provides:       bundled(crate(md-5)) = 0.10.6
Provides:       bundled(crate(md-5)) = 0.11.0
Provides:       bundled(crate(memchr)) = 2.8.4
Provides:       bundled(crate(memmap2)) = 0.9.12
Provides:       bundled(crate(memoffset)) = 0.9.1
Provides:       bundled(crate(minimal-lexical)) = 0.2.1
Provides:       bundled(crate(miniz_oxide)) = 0.8.9
Provides:       bundled(crate(miniz_oxide)) = 0.9.1
Provides:       bundled(crate(mio)) = 1.2.6
Provides:       bundled(crate(muda)) = 0.22.3
Provides:       bundled(crate(native-tls)) = 0.2.18
Provides:       bundled(crate(ndk)) = 0.9.0
Provides:       bundled(crate(ndk-context)) = 0.1.1
Provides:       bundled(crate(ndk-sys)) = 0.6.0+11769913
Provides:       bundled(crate(nix)) = 0.32.0
Provides:       bundled(crate(nom)) = 7.1.3
Provides:       bundled(crate(notify)) = 9.0.1
Provides:       bundled(crate(notify-types)) = 2.3.1
Provides:       bundled(crate(nu-ansi-term)) = 0.50.3
Provides:       bundled(crate(num)) = 0.4.3
Provides:       bundled(crate(num-bigint)) = 0.4.8
Provides:       bundled(crate(num-bigint-dig)) = 0.9.1
Provides:       bundled(crate(num-complex)) = 0.4.6
Provides:       bundled(crate(num-conv)) = 0.2.2
Provides:       bundled(crate(num-derive)) = 0.4.2
Provides:       bundled(crate(num-derive)) = 0.5.1
Provides:       bundled(crate(num_enum)) = 0.7.6
Provides:       bundled(crate(num_enum_derive)) = 0.7.6
Provides:       bundled(crate(num-integer)) = 0.1.47
Provides:       bundled(crate(num-iter)) = 0.1.46
Provides:       bundled(crate(num-rational)) = 0.4.2
Provides:       bundled(crate(num-traits)) = 0.2.19
Provides:       bundled(crate(objc)) = 0.2.7
Provides:       bundled(crate(objc2)) = 0.6.5
Provides:       bundled(crate(objc2-app-kit)) = 0.3.2
Provides:       bundled(crate(objc2-audio-toolbox)) = 0.3.2
Provides:       bundled(crate(objc2-avf-audio)) = 0.3.2
Provides:       bundled(crate(objc2-core-audio)) = 0.3.2
Provides:       bundled(crate(objc2-core-audio-types)) = 0.3.2
Provides:       bundled(crate(objc2-core-foundation)) = 0.3.2
Provides:       bundled(crate(objc2-core-graphics)) = 0.3.2
Provides:       bundled(crate(objc2-core-services)) = 0.3.2
Provides:       bundled(crate(objc2-encode)) = 4.1.0
Provides:       bundled(crate(objc2-foundation)) = 0.3.2
Provides:       bundled(crate(objc2-ui-kit)) = 0.3.2
Provides:       bundled(crate(objc-foundation)) = 0.1.1
Provides:       bundled(crate(objc_id)) = 0.1.1
Provides:       bundled(crate(octets)) = 0.3.7
Provides:       bundled(crate(oid)) = 0.2.1
Provides:       bundled(crate(oid-registry)) = 0.8.1
Provides:       bundled(crate(once_cell)) = 1.21.4
Provides:       bundled(crate(once_cell_polyfill)) = 1.70.2
Provides:       bundled(crate(oo7)) = 0.7.3
Provides:       bundled(crate(oorandom)) = 11.1.5
Provides:       bundled(crate(openh264)) = 0.9.10
Provides:       bundled(crate(openh264-sys2)) = 0.9.10
Provides:       bundled(crate(openssl)) = 0.10.83
Provides:       bundled(crate(openssl-macros)) = 0.1.2
Provides:       bundled(crate(openssl-probe)) = 0.2.2
Provides:       bundled(crate(openssl-sys)) = 0.9.119
Provides:       bundled(crate(option-ext)) = 0.2.0
Provides:       bundled(crate(ordered-stream)) = 0.2.1
Provides:       bundled(crate(p256)) = 0.14.0
Provides:       bundled(crate(p384)) = 0.14.0
Provides:       bundled(crate(p521)) = 0.14.1
Provides:       bundled(crate(page_size)) = 0.6.0
Provides:       bundled(crate(pango)) = 0.22.9
Provides:       bundled(crate(pango-sys)) = 0.22.11
Provides:       bundled(crate(parking)) = 2.2.1
Provides:       bundled(crate(password-hash)) = 0.6.1
Provides:       bundled(crate(pastey)) = 0.2.3
Provides:       bundled(crate(pbkdf2)) = 0.13.0
Provides:       bundled(crate(pem)) = 3.0.6
Provides:       bundled(crate(pem-rfc7468)) = 1.0.0
Provides:       bundled(crate(percent-encoding)) = 2.3.2
Provides:       bundled(crate(phc)) = 0.6.1
Provides:       bundled(crate(picky-7.0.0)) = rc.31
Provides:       bundled(crate(picky-asn1)) = 0.10.3
Provides:       bundled(crate(picky-asn1-der)) = 0.5.9
Provides:       bundled(crate(picky-asn1-x509)) = 0.16.2
Provides:       bundled(crate(picky-krb)) = 0.13.3
Provides:       bundled(crate(pico-args)) = 0.5.0
Provides:       bundled(crate(pin-project-lite)) = 0.2.19
Provides:       bundled(crate(pin-utils)) = 0.1.1
Provides:       bundled(crate(pkcs1)) = 0.8.0
Provides:       bundled(crate(pkcs8)) = 0.11.0
Provides:       bundled(crate(pkg-config)) = 0.3.34
Provides:       bundled(crate(plotters)) = 0.3.7
Provides:       bundled(crate(plotters-backend)) = 0.3.7
Provides:       bundled(crate(plotters-svg)) = 0.3.7
Provides:       bundled(crate(png)) = 0.18.1
Provides:       bundled(crate(polycool)) = 0.4.0
Provides:       bundled(crate(polyval)) = 0.7.3
Provides:       bundled(crate(portpicker)) = 0.1.1
Provides:       bundled(crate(potential_utf)) = 0.1.6
Provides:       bundled(crate(powerfmt)) = 0.2.1
Provides:       bundled(crate(ppmd-rust)) = 1.6.0
Provides:       bundled(crate(ppv-lite86)) = 0.2.21
Provides:       bundled(crate(primefield)) = 0.14.0
Provides:       bundled(crate(primeorder)) = 0.14.0
Provides:       bundled(crate(proc-macro2)) = 1.0.107
Provides:       bundled(crate(proc-macro-crate)) = 3.5.0
Provides:       bundled(crate(proptest)) = 1.12.0
Provides:       bundled(crate(quick-error)) = 1.2.3
Provides:       bundled(crate(quick-error)) = 2.0.1
Provides:       bundled(crate(quick-xml)) = 0.43.0
Provides:       bundled(crate(quinn)) = 0.11.12
Provides:       bundled(crate(quinn-proto)) = 0.11.19
Provides:       bundled(crate(quinn-udp)) = 0.5.16
Provides:       bundled(crate(quote)) = 1.0.47
Provides:       bundled(crate(radium)) = 0.7.0
Provides:       bundled(crate(rand)) = 0.10.5
Provides:       bundled(crate(rand)) = 0.8.8
Provides:       bundled(crate(rand)) = 0.9.5
Provides:       bundled(crate(rand_chacha)) = 0.3.1
Provides:       bundled(crate(rand_chacha)) = 0.9.0
Provides:       bundled(crate(rand_core)) = 0.10.1
Provides:       bundled(crate(rand_core)) = 0.6.4
Provides:       bundled(crate(rand_core)) = 0.9.5
Provides:       bundled(crate(rand_pcg)) = 0.10.3
Provides:       bundled(crate(rand_xorshift)) = 0.5.0
Provides:       bundled(crate(rayon)) = 1.12.0
Provides:       bundled(crate(rayon-core)) = 1.13.0
Provides:       bundled(crate(rc2)) = 0.9.0
Provides:       bundled(crate(rc4)) = 0.2.0
Provides:       bundled(crate(rcgen)) = 0.14.12
Provides:       bundled(crate(read-fonts)) = 0.47.0
Provides:       bundled(crate(redox_users)) = 0.5.3
Provides:       bundled(crate(r-efi)) = 5.3.0
Provides:       bundled(crate(r-efi)) = 7.2.0
Provides:       bundled(crate(regex)) = 1.13.2
Provides:       bundled(crate(regex-automata)) = 0.4.19
Provides:       bundled(crate(regex-syntax)) = 0.8.12
Provides:       bundled(crate(reqwest)) = 0.13.5
Provides:       bundled(crate(resvg)) = 0.51.0
Provides:       bundled(crate(rfc6979)) = 0.6.0
Provides:       bundled(crate(rgb)) = 0.8.53
Provides:       bundled(crate(ring)) = 0.17.14
Provides:       bundled(crate(roff)) = 1.1.1
Provides:       bundled(crate(roxmltree)) = 0.21.3
Provides:       bundled(crate(rpassword)) = 7.5.5
Provides:       bundled(crate(rsa)) = 0.10.0
Provides:       bundled(crate(rtoolbox)) = 0.0.7
Provides:       bundled(crate(rustc-hash)) = 2.1.5
Provides:       bundled(crate(rustc_version)) = 0.4.1
Provides:       bundled(crate(rusticata-macros)) = 4.1.0
Provides:       bundled(crate(rustix)) = 1.1.7
Provides:       bundled(crate(rustls)) = 0.23.49
Provides:       bundled(crate(rustls-native-certs)) = 0.8.5
Provides:       bundled(crate(rustls-pki-types)) = 1.16.0
Provides:       bundled(crate(rustls-platform-verifier)) = 0.7.1
Provides:       bundled(crate(rustls-platform-verifier-android)) = 0.2.0
Provides:       bundled(crate(rustls-webpki)) = 0.103.17
Provides:       bundled(crate(rustversion)) = 1.0.23
Provides:       bundled(crate(rusty-fork)) = 0.3.1
Provides:       bundled(crate(ryu)) = 1.0.23
Provides:       bundled(crate(safe_arch)) = 0.7.4
Provides:       bundled(crate(same-file)) = 1.0.6
Provides:       bundled(crate(schannel)) = 0.1.31
Provides:       bundled(crate(scopeguard)) = 1.2.0
Provides:       bundled(crate(sec1)) = 0.8.1
Provides:       bundled(crate(secrecy)) = 0.10.3
Provides:       bundled(crate(security-framework)) = 3.7.0
Provides:       bundled(crate(security-framework-sys)) = 2.17.0
Provides:       bundled(crate(semver)) = 1.0.28
Provides:       bundled(crate(serde)) = 1.0.230
Provides:       bundled(crate(serde_bytes)) = 0.11.19
Provides:       bundled(crate(serde_core)) = 1.0.230
Provides:       bundled(crate(serdect)) = 0.4.3
Provides:       bundled(crate(serde_derive)) = 1.0.230
Provides:       bundled(crate(serde_json)) = 1.0.157
Provides:       bundled(crate(serde_repr)) = 0.1.21
Provides:       bundled(crate(serde_spanned)) = 1.1.3
Provides:       bundled(crate(serde_yaml_ng)) = 0.10.0
Provides:       bundled(crate(sha1)) = 0.10.7
Provides:       bundled(crate(sha1)) = 0.11.0
Provides:       bundled(crate(sha1_smol)) = 1.0.1
Provides:       bundled(crate(sha2)) = 0.10.9
Provides:       bundled(crate(sha2)) = 0.11.3
Provides:       bundled(crate(sha3)) = 0.12.0
Provides:       bundled(crate(sharded-slab)) = 0.1.7
Provides:       bundled(crate(shellexpand)) = 3.1.2
Provides:       bundled(crate(shell-words)) = 1.1.1
Provides:       bundled(crate(shlex)) = 2.0.1
Provides:       bundled(crate(signal-hook-registry)) = 1.4.9
Provides:       bundled(crate(signature)) = 3.0.0
Provides:       bundled(crate(simd-adler32)) = 0.3.10
Provides:       bundled(crate(simd_cesu8)) = 1.2.1
Provides:       bundled(crate(simdutf8)) = 0.1.5
Provides:       bundled(crate(simplecss)) = 0.2.2
Provides:       bundled(crate(siphasher)) = 1.0.6
Provides:       bundled(crate(skrifa)) = 0.50.0
Provides:       bundled(crate(slab)) = 0.4.12
Provides:       bundled(crate(slotmap)) = 1.1.1
Provides:       bundled(crate(slug)) = 0.1.6
Provides:       bundled(crate(smallvec)) = 1.16.7
Provides:       bundled(crate(socket2)) = 0.6.7
Provides:       bundled(crate(soup3)) = 0.9.0
Provides:       bundled(crate(soup3-sys)) = 0.9.0
Provides:       bundled(crate(spin)) = 0.9.9
Provides:       bundled(crate(spki)) = 0.8.1
Provides:       bundled(crate(sponge-cursor)) = 0.1.0
Provides:       bundled(crate(sspi)) = 0.24.0
Provides:       bundled(crate(stable_deref_trait)) = 1.2.1
Provides:       bundled(crate(strict-num)) = 0.1.1
Provides:       bundled(crate(strsim)) = 0.11.1
Provides:       bundled(crate(subtle)) = 2.6.1
Provides:       bundled(crate(svgtypes)) = 0.16.2
Provides:       bundled(crate(syn)) = 2.0.119
Provides:       bundled(crate(syn)) = 3.0.10
Provides:       bundled(crate(sync_wrapper)) = 1.0.3
Provides:       bundled(crate(synstructure)) = 0.13.2
Provides:       bundled(crate(synstructure)) = 0.14.0
Provides:       bundled(crate(system-configuration)) = 0.8.0
Provides:       bundled(crate(system-configuration-sys)) = 0.6.0
Provides:       bundled(crate(system-deps)) = 7.0.8
Provides:       bundled(crate(system-deps)) = 9.0.1
Provides:       bundled(crate(tap)) = 1.0.1
Provides:       bundled(crate(tar)) = 0.4.47
Provides:       bundled(crate(target-lexicon)) = 0.13.5
Provides:       bundled(crate(temp-dir)) = 0.1.16
Provides:       bundled(crate(tempfile)) = 3.27.0
Provides:       bundled(crate(thiserror)) = 1.0.69
Provides:       bundled(crate(thiserror)) = 2.0.24
Provides:       bundled(crate(thiserror-impl)) = 1.0.69
Provides:       bundled(crate(thiserror-impl)) = 2.0.24
Provides:       bundled(crate(thread_local)) = 1.1.10
Provides:       bundled(crate(time)) = 0.3.55
Provides:       bundled(crate(time-core)) = 0.1.9
Provides:       bundled(crate(time-macros)) = 0.2.32
Provides:       bundled(crate(tiny-skia)) = 0.12.0
Provides:       bundled(crate(tiny-skia-path)) = 0.12.0
Provides:       bundled(crate(tinystr)) = 0.8.5
Provides:       bundled(crate(tinytemplate)) = 1.2.1
Provides:       bundled(crate(tinyvec)) = 1.13.3
Provides:       bundled(crate(tls_codec)) = 0.4.2
Provides:       bundled(crate(tls_codec_derive)) = 0.4.2
Provides:       bundled(crate(tokio)) = 1.55.0
Provides:       bundled(crate(tokio-macros)) = 2.7.2
Provides:       bundled(crate(tokio-native-tls)) = 0.3.1
Provides:       bundled(crate(tokio-rustls)) = 0.26.6
Provides:       bundled(crate(tokio-socks)) = 0.5.3
Provides:       bundled(crate(tokio-stream)) = 0.1.19
Provides:       bundled(crate(tokio-tungstenite)) = 0.29.0
Provides:       bundled(crate(tokio-util)) = 0.7.20
Provides:       bundled(crate(toml-1.2.3+spec)) = 1.1.0
Provides:       bundled(crate(toml_datetime-1.1.3+spec)) = 1.1.0
Provides:       bundled(crate(toml_edit-0.25.22+spec)) = 1.1.0
Provides:       bundled(crate(toml_parser-1.1.7+spec)) = 1.1.0
Provides:       bundled(crate(toml_writer-1.2.0+spec)) = 1.1.0
Provides:       bundled(crate(tower)) = 0.5.3
Provides:       bundled(crate(tower-http)) = 0.6.11
Provides:       bundled(crate(tower-layer)) = 0.3.3
Provides:       bundled(crate(tower-service)) = 0.3.3
Provides:       bundled(crate(tracing)) = 0.1.45
Provides:       bundled(crate(tracing-attributes)) = 0.1.32
Provides:       bundled(crate(tracing-core)) = 0.1.37
Provides:       bundled(crate(tracing-log)) = 0.2.0
Provides:       bundled(crate(tracing-subscriber)) = 0.3.24
Provides:       bundled(crate(tray-icon)) = 0.29.0
Provides:       bundled(crate(try-lock)) = 0.2.5
Provides:       bundled(crate(tungstenite)) = 0.29.0
Provides:       bundled(crate(typed-path)) = 0.13.0
Provides:       bundled(crate(typenum)) = 1.20.1
Provides:       bundled(crate(uds_windows)) = 1.2.1
Provides:       bundled(crate(unarray)) = 0.1.4
Provides:       bundled(crate(unicode-bidi)) = 0.3.18
Provides:       bundled(crate(unicode-ident)) = 1.0.27
Provides:       bundled(crate(unicode-script)) = 0.5.9
Provides:       bundled(crate(unicode-segmentation)) = 1.14.0
Provides:       bundled(crate(unicode-vo)) = 0.1.0
Provides:       bundled(crate(universal-hash)) = 0.6.1
Provides:       bundled(crate(unsafe-libyaml)) = 0.2.11
Provides:       bundled(crate(untrusted)) = 0.9.0
Provides:       bundled(crate(url)) = 2.5.9
Provides:       bundled(crate(usvg)) = 0.51.0
Provides:       bundled(crate(utf8_iter)) = 1.1.0
Provides:       bundled(crate(utf8parse)) = 0.2.2
Provides:       bundled(crate(utf_types)) = 1.0.0
Provides:       bundled(crate(uuid)) = 1.30.0
Provides:       bundled(crate(uuid-rng-internal)) = 1.30.0
Provides:       bundled(crate(valuable)) = 0.1.1
Provides:       bundled(crate(vcpkg)) = 0.2.15
Provides:       bundled(crate(version_check)) = 0.9.5
Provides:       bundled(crate(version-compare)) = 0.2.2
Provides:       bundled(crate(vnc-rs)) = 0.6.1
Provides:       bundled(crate(vte4)) = 0.10.0
Provides:       bundled(crate(vte4-sys)) = 0.10.0
Provides:       bundled(crate(wait-timeout)) = 0.2.1
Provides:       bundled(crate(walkdir)) = 2.5.1
Provides:       bundled(crate(want)) = 0.3.2
Provides:       bundled(crate(wasi-0.11.1+wasi-snapshot)) = preview1
Provides:       bundled(crate(wasip2-1.0.4+wasi)) = 0.2.12
Provides:       bundled(crate(wasm-bindgen)) = 0.2.130
Provides:       bundled(crate(wasm-bindgen-futures)) = 0.4.80
Provides:       bundled(crate(wasm-bindgen-macro)) = 0.2.130
Provides:       bundled(crate(wasm-bindgen-macro-support)) = 0.2.130
Provides:       bundled(crate(wasm-bindgen-shared)) = 0.2.130
Provides:       bundled(crate(wasm-streams)) = 0.5.0
Provides:       bundled(crate(webkit6)) = 0.6.1
Provides:       bundled(crate(webkit6-sys)) = 0.6.0
Provides:       bundled(crate(webpki-root-certs)) = 1.0.12
Provides:       bundled(crate(web-sys)) = 0.3.107
Provides:       bundled(crate(web-time)) = 1.1.0
Provides:       bundled(crate(weezl)) = 0.1.12
Provides:       bundled(crate(wide)) = 0.7.33
Provides:       bundled(crate(wide)) = 1.8.0
Provides:       bundled(crate(widestring)) = 1.2.1
Provides:       bundled(crate(winapi)) = 0.3.9
Provides:       bundled(crate(winapi-i686-pc-windows-gnu)) = 0.4.0
Provides:       bundled(crate(winapi-util)) = 0.1.11
Provides:       bundled(crate(winapi-x86_64-pc-windows-gnu)) = 0.4.0
Provides:       bundled(crate(windows)) = 0.62.2
Provides:       bundled(crate(windows_aarch64_gnullvm)) = 0.52.6
Provides:       bundled(crate(windows_aarch64_msvc)) = 0.52.6
Provides:       bundled(crate(windows-collections)) = 0.3.2
Provides:       bundled(crate(windows-core)) = 0.62.2
Provides:       bundled(crate(windows-future)) = 0.3.2
Provides:       bundled(crate(windows_i686_gnu)) = 0.52.6
Provides:       bundled(crate(windows_i686_gnullvm)) = 0.52.6
Provides:       bundled(crate(windows_i686_msvc)) = 0.52.6
Provides:       bundled(crate(windows-implement)) = 0.60.2
Provides:       bundled(crate(windows-interface)) = 0.59.3
Provides:       bundled(crate(windows-link)) = 0.100.0
Provides:       bundled(crate(windows-link)) = 0.101.0
Provides:       bundled(crate(windows-link)) = 0.2.1
Provides:       bundled(crate(windows-numerics)) = 0.3.1
Provides:       bundled(crate(windows-registry)) = 0.101.0
Provides:       bundled(crate(windows-registry)) = 0.6.1
Provides:       bundled(crate(windows-result)) = 0.101.0
Provides:       bundled(crate(windows-result)) = 0.4.1
Provides:       bundled(crate(windows-strings)) = 0.101.0
Provides:       bundled(crate(windows-strings)) = 0.5.1
Provides:       bundled(crate(windows-sys)) = 0.101.0
Provides:       bundled(crate(windows-sys)) = 0.52.0
Provides:       bundled(crate(windows-sys)) = 0.61.2
Provides:       bundled(crate(windows-targets)) = 0.52.6
Provides:       bundled(crate(windows-threading)) = 0.2.1
Provides:       bundled(crate(windows_x86_64_gnu)) = 0.52.6
Provides:       bundled(crate(windows_x86_64_gnullvm)) = 0.52.6
Provides:       bundled(crate(windows_x86_64_msvc)) = 0.52.6
Provides:       bundled(crate(winnow)) = 1.0.5
Provides:       bundled(crate(winscard)) = 0.5.0
Provides:       bundled(crate(wit-bindgen)) = 0.57.1
Provides:       bundled(crate(wnaf)) = 0.14.1
Provides:       bundled(crate(writeable)) = 0.6.4
Provides:       bundled(crate(wtransport)) = 0.7.2
Provides:       bundled(crate(wtransport-proto)) = 0.7.2
Provides:       bundled(crate(wyz)) = 0.5.1
Provides:       bundled(crate(x25519-dalek)) = 3.0.0
Provides:       bundled(crate(x509-cert)) = 0.3.2
Provides:       bundled(crate(x509-parser)) = 0.18.1
Provides:       bundled(crate(xattr)) = 1.7.0
Provides:       bundled(crate(xmlwriter)) = 0.1.0
Provides:       bundled(crate(xxhash-rust)) = 0.8.21
Provides:       bundled(crate(yasna)) = 0.6.0
Provides:       bundled(crate(yoke)) = 0.8.4
Provides:       bundled(crate(yoke-derive)) = 0.8.4
Provides:       bundled(crate(yuv)) = 0.8.23
Provides:       bundled(crate(zbus)) = 5.19.0
Provides:       bundled(crate(zbus)) = 6.8.0
Provides:       bundled(crate(zbus_macros)) = 5.19.0
Provides:       bundled(crate(zbus_macros)) = 6.8.0
Provides:       bundled(crate(zbus_names)) = 4.3.5
Provides:       bundled(crate(zbus_utils)) = 6.2.0
Provides:       bundled(crate(zcheapstr)) = 1.4.0
Provides:       bundled(crate(zerocopy)) = 0.8.66
Provides:       bundled(crate(zerocopy-derive)) = 0.8.66
Provides:       bundled(crate(zerofrom)) = 0.1.8
Provides:       bundled(crate(zerofrom-derive)) = 0.1.8
Provides:       bundled(crate(zeroize)) = 1.9.2
Provides:       bundled(crate(zeroize_derive)) = 1.5.0
Provides:       bundled(crate(zerotrie)) = 0.2.5
Provides:       bundled(crate(zerovec)) = 0.11.9
Provides:       bundled(crate(zerovec-derive)) = 0.11.7
Provides:       bundled(crate(zgvariant)) = 2.0.0
Provides:       bundled(crate(zgvariant_derive)) = 2.0.0
Provides:       bundled(crate(zip)) = 9.10.1
Provides:       bundled(crate(zlib-rs)) = 0.6.10
Provides:       bundled(crate(zmij)) = 1.0.23
Provides:       bundled(crate(zocket)) = 0.2.1
Provides:       bundled(crate(zopfli)) = 0.8.4
Provides:       bundled(crate(zoter)) = 0.3.0
Provides:       bundled(crate(zruntime)) = 0.2.5
Provides:       bundled(crate(zstd)) = 0.14.6
Provides:       bundled(crate(zstd-safe)) = 8.5.0
Provides:       bundled(crate(zstd-sys)) = 2.2.1+zstd.1.6.0
Provides:       bundled(crate(zune-core)) = 0.5.6
Provides:       bundled(crate(zune-jpeg)) = 0.5.19
Provides:       bundled(crate(zvariant)) = 5.15.1
Provides:       bundled(crate(zvariant_derive)) = 5.15.1
Provides:       bundled(crate(zvariant_utils)) = 4.2.0
%endif


%description
RustConn is a modern connection manager for Linux with a GTK4/Wayland-native
interface. Manage SSH, RDP, VNC, SPICE, MOSH, Telnet, Serial, Kubernetes, and
Zero Trust connections from a single application. Terminals and RDP and VNC
sessions open inside the window; SPICE sessions open in an external viewer
(remote-viewer). Some features use other command-line tools, such as a cloud
provider's CLI for Zero Trust connections or a password manager's client.


%prep

%autosetup -p1 -n %{pkgname}-%{version} %{?with_vendor:-a1}

mkdir docs_rpm
cp -p docs/{BITWARDEN_SETUP,CLI_REFERENCE,INSTALL,USER_GUIDE,ZERO_TRUST}.md docs_rpm/

sed -e '/<icon type="stock">/d' -i %{name}/assets/%{appname}.metainfo.xml

find -name '*.rs' -exec chmod -x {} ';'

%if %{with vendor}
%cargo_prep -v vendor
%else
%cargo_prep
%generate_buildrequires -n -f full
%cargo_generate_buildrequires
%endif


%build
GTK_VERSION=$(pkg-config --modversion gtk4 2>/dev/null)
ADW_VERSION=$(pkg-config --modversion libadwaita-1 2>/dev/null)
VTE_VERSION=$(pkg-config --modversion vte-2.91-gtk4 2>/dev/null)

FEATURES="tray,system-keyring,vnc-embedded,rdp-embedded,gfx-h264,rdp-audio,rd-gateway,wayland-native,bitwarden-serve,web-embedded"

if pkg-config --atleast-version=1.10 libadwaita-1 2>/dev/null; then
  FEATURES="$FEATURES,adw-1-10"
  FEATURES+=",adw-1-10"
elif pkg-config --atleast-version=1.8 libadwaita-1 2>/dev/null; then
  FEATURES+=",adw-1-8"
fi
if pkg-config --atleast-version=4.24 gtk4 2>/dev/null; then
  FEATURES+=",gtk-4-24"
elif pkg-config --atleast-version=4.22 gtk4 2>/dev/null; then
  FEATURES+=",gtk-4-22"
fi
if pkg-config --atleast-version=0.84 vte-2.91-gtk4 2>/dev/null; then
  FEATURES+=",vte-0-84"
elif pkg-config --atleast-version=0.78 vte-2.91-gtk4 2>/dev/null; then
  FEATURES+=",vte-0-78"
fi

%cargo_build -n -f "${FEATURES}" -- --package %{name}
%cargo_build -n -f full -- --package %{name}-cli
%{cargo_license_summary}
%{cargo_license} > LICENSE.dependencies
%if %{with vendor}
%{cargo_vendor_manifest}
%endif


%install
mkdir -p %{buildroot}%{_bindir}
install -pm0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -pm0755 target/release/%{name}-cli %{buildroot}%{_bindir}/%{name}-cli

mkdir -p %{buildroot}%{_datadir}/applications
desktop-file-install \
  --dir %{buildroot}%{_datadir}/applications \
  %{name}/assets/%{appname}.desktop

mkdir -p %{buildroot}%{_datadir}/icons/hicolor/scalable/apps
install -pm0644 %{name}/assets/icons/hicolor/scalable/apps/%{appname}.svg \
  %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{appname}.svg

for res in 128 256 ;do
  dir=%{buildroot}%{_datadir}/icons/hicolor/${res}x${res}/apps
  mkdir -p ${dir}
  install -pm0644 %{name}/assets/icons/hicolor/${res}x${res}/apps/%{appname}.png \
    ${dir}/%{appname}.png
done

mkdir -p %{buildroot}%{_datadir}/mime/packages
install -pm0644 %{name}/assets/%{appname}-{rdp,vv}.xml \
  %{buildroot}%{_datadir}/mime/packages/

mkdir -p %{buildroot}%{_metainfodir}
install -pm0644 %{name}/assets/%{appname}.metainfo.xml %{buildroot}%{_metainfodir}/

for langfile in po/*.po; do
  lang=$(basename "${langfile}" .po)
  dir="%{buildroot}%{_datadir}/locale/${lang}/LC_MESSAGES"
  mkdir -p "${dir}"
  msgfmt -o "${dir}/%{name}.mo" "${langfile}"
done

%find_lang %{name}


%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appname}.desktop
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/%{appname}.metainfo.xml


%files -f %{name}.lang
%license LICENSE
%license LICENSE.dependencies
%if %{with vendor}
%license cargo-vendor.txt
%endif
%doc README.md TRADEMARKS.md docs_rpm/*.md
%{_bindir}/%{name}
%{_bindir}/%{name}-cli
%{_datadir}/applications/%{appname}.desktop
%{_datadir}/icons/hicolor/*/*/%{appname}*
%{_datadir}/mime/packages/%{appname}-*.xml
%{_metainfodir}/%{appname}.metainfo.xml


%changelog
* Fri Dec 25 2026 Phantom X <megaphantomx at hotmail dot com> - 0.29.3-1
- 0.29.3

* Thu Dec 24 2026 Phantom X <megaphantomx at hotmail dot com> - 0.29.2-1
- 0.29.2

* Mon Dec 21 2026 Phantom X <megaphantomx at hotmail dot com> - 0.29.0-1
- 0.29.0

* Sat Dec 19 2026 Phantom X <megaphantomx at hotmail dot com> - 0.28.1-1
- 0.28.1

* Thu Dec 17 2026 Phantom X <megaphantomx at hotmail dot com> - 0.28.0-1
- 0.28.0

* Tue Dec 01 2026 Phantom X <megaphantomx at hotmail dot com> - 0.26.8-1
- Initial spec

