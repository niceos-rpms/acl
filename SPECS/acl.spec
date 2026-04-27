%bcond_with 32bit

Name:           acl
Version:        2.3.2
Release:        1%{?dist}
Summary:        Utilities for managing Access Control Lists (ACLs) in the file system
Summary(ru):    Утилиты для управления списками контроля доступа (ACL) в файловой системе
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://savannah.nongnu.org/projects/%{name}
Source0:        https://download.savannah.gnu.org/releases/%{name}/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       libacl = %{version}-%{release}

BuildRequires:  attr-devel

%description
This package contains the command-line utilities (chacl, getfacl, setfacl) for viewing and
manipulating POSIX Access Control Lists (ACLs) on supported filesystems.

%description -l ru
Этот пакет содержит утилиты командной строки (chacl, getfacl, setfacl) для просмотра и
управления POSIX-списками контроля доступа (ACL) в поддерживаемых файловых системах.

%package -n libacl
Summary:        Library for managing Access Control Lists (ACL)
Summary(ru):    Библиотека для управления списками контроля доступа (ACL)
License:        LGPL-2.1-or-later
Requires:       attr

%description -n libacl
The libacl package contains the shared library that provides POSIX ACL manipulation
interfaces for applications.

%description -l ru -n libacl
Пакет libacl содержит разделяемую библиотеку, предоставляющую приложениям интерфейсы для
работы с POSIX ACL.

%package -n libacl-devel
Summary:        Development files for the Access Control List (ACL) library
Summary(ru):    Файлы для разработки для библиотеки управления списками контроля доступа (ACL)
License:        LGPL-2.1-or-later
Requires:       libacl = %{version}-%{release}
Requires:       attr-devel

%description -n libacl-devel
The libacl-devel package contains headers, the shared library linker symlink and pkg-config
data for developing applications that use libacl.

%description -l ru -n libacl-devel
Пакет libacl-devel содержит заголовочные файлы, линкерный symlink для разделяемой библиотеки
и данные pkg-config для разработки приложений, использующих libacl.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 \
    --disable-static \
    --docdir=/usr/share/doc/%{name}-%{version}

%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
CC="gcc -m32" ../configure \
    --prefix=/usr \
    --disable-static \
    --libdir=/usr/lib32 \
    --libexecdir=/usr/lib32 \
    --host=i686-pc-linux-gnu
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

%find_lang %{name}

%check
# RU: Проверка требует поддержки ACL в файловой системе сборочного chroot; при отсутствии — тесты пропускаются.
# EN: The check requires ACL support in the build chroot filesystem; if unavailable, tests are skipped.
if ./setfacl -m u:$(id -u):rwx .; then
  %make_build check
else
  echo '*** The chroot filesystem does not support all ACL options ***'
  echo '*** Файловая система в chroot не поддерживает все опции ACL ***'
fi

%post -n libacl -p /sbin/ldconfig
%postun -n libacl -p /sbin/ldconfig

%files -f %{name}.lang
%defattr(-,root,root)
%{_bindir}/chacl
%{_bindir}/getfacl
%{_bindir}/setfacl
%{_mandir}/man1/chacl.1*
%{_mandir}/man1/getfacl.1*
%{_mandir}/man1/setfacl.1*
%{_mandir}/man5/acl.5*
%{_docdir}/%{name}-%{version}/*

%files -n libacl
%defattr(-,root,root)
%{_libdir}/libacl.so.*

%files -n libacl-devel
%defattr(-,root,root)
%{_libdir}/libacl.so
%{_includedir}/%{name}
%{_includedir}/sys/acl.h
%{_mandir}/man3/acl_*
%{_libdir}/pkgconfig/libacl.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 07 2025 NiceOS Team <niceos@ncsgp.ru> - 2.3.2-1
- Initial build for NICE OS
  Первая сборка для НАЙС.ОС
