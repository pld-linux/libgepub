#
# Conditional build:
%bcond_without	static_libs	# static library
#
Summary:	Library for epub documents
Summary(pl.UTF-8):	Biblioteka do obsługi dokumentów epub
Name:		libgepub
Version:	0.7.3
Release:	1
License:	LGPL v2.1+
Group:		X11/Libraries
Source0:	https://download.gnome.org/sources/libgepub/0.7/%{name}-%{version}.tar.xz
# Source0-md5:	3adf97e784af141af24ff967e6dd068e
Patch0:		%{name}-gir.patch
URL:		https://gitlab.gnome.org/GNOME/libgepub
BuildRequires:	glib2-devel >= 2.0
BuildRequires:	gobject-introspection-devel >= 1.30.0
BuildRequires:	gtk-webkit4.1-devel >= 2.36
BuildRequires:	libarchive-devel
BuildRequires:	libsoup3-devel >= 3.0
BuildRequires:	libxml2-devel >= 2.0
BuildRequires:	meson >= 0.50.0
BuildRequires:	ninja >= 1.5
BuildRequires:	pkgconfig
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
libgepub is a GObject based library for handling and rendering epub
documents.

%description -l pl.UTF-8
libgepub to oparta na GObject biblioteka do obsługi i renderowania
dokumentów epub.

%package devel
Summary:	Header files for libgepub library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libgepub
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	glib2-devel%{?_isa} >= 2.0
Requires:	libarchive-devel%{?_isa}
Requires:	libxml2-devel%{?_isa} >= 2.0

%description devel
Header files for libgepub library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libgepub.

%package static
Summary:	Static libgepub library
Summary(pl.UTF-8):	Statyczna biblioteka libgepub
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static libgepub library.

%description static -l pl.UTF-8
Statyczna biblioteka libgepub.

%prep
%setup -q
%patch -P0 -p1

%build
%meson \
	%{!?with_static_libs:--default-library=shared}

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS MAINTAINERS NEWS README TODO
%{_libdir}/libgepub-0.7.so.*.*.*
%ghost %{_libdir}/libgepub-0.7.so.0
%{_libdir}/girepository-1.0/Gepub-0.7.typelib

%files devel
%defattr(644,root,root,755)
%{_libdir}/libgepub-0.7.so
%{_includedir}/libgepub-0.7
%{_pkgconfigdir}/libgepub-0.7.pc
%{_datadir}/gir-1.0/Gepub-0.7.gir

%if %{with static_libs}
%files static
%defattr(644,root,root,755)
%{_libdir}/libgepub-0.7.a
%endif
