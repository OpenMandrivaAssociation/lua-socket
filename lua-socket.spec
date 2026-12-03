%global luaver %(lua -e 'print(_VERSION)' | cut -d ' ' -f 2)
%global lualibdir %{_libdir}/lua/%{luaver}
%global luapkgdir %{_datadir}/lua/%{luaver}

Name:		lua-socket
Version:	3.1.0
Release:	1
Summary:	Network access library for Lua
License:	MIT
Group:		Development/Other
URL:		https://github.com/lunarmodules/luasocket
Source0:	https://github.com/lunarmodules/luasocket/archive/refs/tags/v%{version}.tar.gz#/luasocket-%{version}.tar.gz

BuildRequires:	make
BuildRequires:	lua-devel
BuildRequires:	lua
Requires:	lua
Obsoletes:	%{mklibname luasocket 2} < %{version}-%{release}
Obsoletes:	%{mklibname luasocket 2 -d} < %{version}-%{release}

%description
LuaSocket is a Lua extension library with a C layer for TCP and UDP
and Lua modules for SMTP, HTTP, and FTP.

%prep
%autosetup -n luasocket-%{version}

%build
# CDIR is relative to prefix. An absolute path nests under prefix.
%make_build -C src linux \
	LUAV=%{luaver} \
	PLAT=linux \
	CC=%{__cc} \
	LD=%{__cc} \
	MYCFLAGS="%{optflags} -fPIC"

%install
make -C src install-unix \
	LUAV=%{luaver} \
	PLAT=linux \
	prefix=%{_prefix} \
	CDIR_linux=%{_lib}/lua/%{luaver} \
	DESTDIR=%{buildroot}

%check
export LUA_CPATH="%{buildroot}%{lualibdir}/?.so;%{buildroot}%{lualibdir}/?/core.so;;"
export LUA_PATH="%{buildroot}%{luapkgdir}/?.lua;%{buildroot}%{luapkgdir}/?/init.lua;;"
lua -e 'require("socket"); require("mime"); require("ltn12"); require("socket.url")'

%files
%doc README.md CHANGELOG.md docs
%{lualibdir}/socket
%{lualibdir}/mime
%{luapkgdir}/ltn12.lua
%{luapkgdir}/mime.lua
%{luapkgdir}/socket.lua
%{luapkgdir}/socket
