%bcond_with     bootstrap
%bcond_with     32bit

%global _root_libdir    /%{_lib}

Name:           libtirpc
Version:        1.3.6
Release:        1%{?dist}
Summary:        RPC library for network applications
Summary(ru):    Библиотека RPC для сетевых приложений

License:        SISSL AND BSD-3-Clause
URL:            http://git.linux-nfs.org/?p=steved/libtirpc.git;a=summary
Source0:        http://downloads.sourceforge.net/libtirpc/libtirpc-%{version}.tar.bz2
Patch001:       https://src.fedoraproject.org/rpms/libtirpc/raw/rawhide/f/libtirpc.1.3.7-rc3.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig
%if %{with bootstrap}
BuildRequires:  krb5-devel
%endif

%description
libtirpc is a transport-independent RPC library for UNIX-like systems. It
provides a SunRPC replacement, allowing applications to use RPC over network
transports such as TCP and UDP, while keeping compatibility with existing
RPC-based software.

%description -l ru
libtirpc — библиотека удалённых вызовов процедур (RPC), независимая от
транспорта, для UNIX-подобных систем. Она является заменой устаревшего Sun RPC,
позволяя приложениям использовать RPC поверх таких транспортов, как TCP и UDP,
с сохранением совместимости с существующими RPC-приложениями.

%package        devel
Summary:        Development files for the libtirpc library
Summary(ru):    Файлы разработки для библиотеки libtirpc
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description -n %{name}-devel
The %{name}-devel package contains header files and development symlinks needed
to build applications that use the libtirpc library.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы и ссылки для разработки,
необходимые для сборки приложений, использующих библиотеку libtirpc.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

find . -name '*.orig' -delete

%build
sh autogen.sh
autoreconf -fisv

mkdir -p build64
pushd build64
%configure64
%make_build \
  CUSTOM_LTDL_CFLAGS="%{optflags}" \
  CUSTOM_LTDL_LDFLAGS="%{__global_ldflags}"
popd

%if %{with 32bit}
mkdir -p build32
pushd build32
%configure32
%make_build \
  CUSTOM_LTDL_CFLAGS="%{optflags}" \
  CUSTOM_LTDL_LDFLAGS="%{__global_ldflags}"
popd
%endif

%install
rm -rf %{buildroot}

install -d %{buildroot}%{_sysconfdir}
install -d %{buildroot}%{_root_libdir}
install -d %{buildroot}%{_libdir}/pkgconfig

%make64_install
%if %{with 32bit}
%make32_install
%endif

mv %{buildroot}%{_mandir}/man3 %{buildroot}%{_mandir}/man3t

rm -f %{buildroot}%{_libdir}/libtirpc.a

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%doc AUTHORS ChangeLog NEWS README
%attr(0755,root,root) %{_root_libdir}/libtirpc.so.*
%config(noreplace) %{_sysconfdir}/netconfig
%config(noreplace) %{_sysconfdir}/bindresvport.blacklist
%{_mandir}/*/*


%files devel
%{!?_licensedir:%global license %%doc}
%license COPYING
%dir %{_includedir}/tirpc
%dir %{_includedir}/tirpc/rpc
%dir %{_includedir}/tirpc/rpcsvc
%attr(0755,root,root) %{_root_libdir}/libtirpc.so
%{_libdir}/pkgconfig/libtirpc.pc
%{_includedir}/tirpc/netconfig.h
%{_includedir}/tirpc/rpc/auth.h
%{_includedir}/tirpc/rpc/auth_des.h
%{_includedir}/tirpc/rpc/auth_gss.h
%{_includedir}/tirpc/rpc/auth_unix.h
%{_includedir}/tirpc/rpc/des.h
%{_includedir}/tirpc/rpc/des_crypt.h
%{_includedir}/tirpc/rpc/rpcsec_gss.h
%{_includedir}/tirpc/rpc/clnt.h
%{_includedir}/tirpc/rpc/clnt_soc.h
%{_includedir}/tirpc/rpc/clnt_stat.h
%{_includedir}/tirpc/rpc/key_prot.h
%{_includedir}/tirpc/rpc/nettype.h
%{_includedir}/tirpc/rpc/pmap_clnt.h
%{_includedir}/tirpc/rpc/pmap_prot.h
%{_includedir}/tirpc/rpc/pmap_rmt.h
%{_includedir}/tirpc/rpc/raw.h
%{_includedir}/tirpc/rpc/rpc.h
%{_includedir}/tirpc/rpc/rpc_com.h
%{_includedir}/tirpc/rpc/rpc_msg.h
%{_includedir}/tirpc/rpc/rpcb_clnt.h
%{_includedir}/tirpc/rpc/rpcb_prot.h
%{_includedir}/tirpc/rpc/rpcb_prot.x
%{_includedir}/tirpc/rpc/rpcent.h
%{_includedir}/tirpc/rpc/svc.h
%{_includedir}/tirpc/rpc/svc_auth.h
%{_includedir}/tirpc/rpc/svc_auth_gss.h
%{_includedir}/tirpc/rpc/svc_dg.h
%{_includedir}/tirpc/rpc/svc_mt.h
%{_includedir}/tirpc/rpc/svc_soc.h
%{_includedir}/tirpc/rpc/types.h
%{_includedir}/tirpc/rpc/xdr.h
%{_includedir}/tirpc/rpcsvc/crypt.h
%{_includedir}/tirpc/rpcsvc/crypt.x

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
