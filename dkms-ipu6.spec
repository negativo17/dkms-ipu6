%global commit e52f5e8f1da6aac7063358ec85514d603e51e44e
%global shortcommit %{sub %{commit} 1 7}
%global date 20261104

%global debug_package %{nil}
%global dkms_name ipu6

Name:       dkms-%{dkms_name}
Version:    0^%{date}git%{shortcommit}
Release:    2%{?dist}
Summary:    Kernel drivers for the IPU 6 and sensors
License:    GPLv3
URL:        https://github.com/intel/ipu6-drivers
BuildArch:  noarch

Source0:    %{url}/archive/%{commit}.tar.gz#/ipu6-drivers-%{shortcommit}.tar.gz
Patch0:     ipu6-drivers-kvers.patch

Provides:   %{dkms_name}-kmod = %{version}
Requires:   dkms
Requires(post): dkms
Requires(preun): dkms

%description
Kernel drivers for the IPU 6 and sensors. It supports MIPI cameras through the
IPU6 on Intel platforms.

%prep
%autosetup -p1 -n ipu6-drivers-%{commit}
rm -fr .github

sed -i -e 's/PACKAGE_VERSION=.*/PACKAGE_VERSION=%{version}/g' dkms.conf

%build

%install
# Create empty tree:
mkdir -p %{buildroot}%{_usrsrc}/%{dkms_name}-%{version}/
cp -fr * %{buildroot}%{_usrsrc}/%{dkms_name}-%{version}/

%post
dkms add -m %{dkms_name} -v %{version} -q || :
# Rebuild and make available for the currently running kernel:
dkms build -m %{dkms_name} -v %{version} -q || :
dkms install -m %{dkms_name} -v %{version} -q --force || :

%preun
# Remove all versions from DKMS registry:
dkms remove -m %{dkms_name} -v %{version} -q --all || :

%files
%{_usrsrc}/%{dkms_name}-%{version}

%changelog
* Mon Nov 30 2026 Simone Caronni <negativo17@gmail.com> - 0^20261104gite52f5e8-2
- Require dkms for the scriptlets.

* Sun Nov 08 2026 Simone Caronni <negativo17@gmail.com> - 0^20261104gite52f5e8-1
- Update to latest snapshot.

* Tue Sep 22 2026 Simone Caronni <negativo17@gmail.com> - 0^20260819git71bddb5-2
- Enable AUTOINSTALL in dkms.conf.

* Sun Sep 06 2026 Simone Caronni <negativo17@gmail.com> - 0^20260819git71bddb5-1
- Update to latest snapshot.

* Wed Aug 12 2026 Simone Caronni <negativo17@gmail.com> - 0^20260713gitc09fa9a-1
- Update to latest snapshot.

* Mon Jul 13 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617git0d5ba31-14
- Do not build the imx471 sensor module on kernel 7.1 and newer.

* Thu Jul 09 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617git0d5ba31-13
- Use a running module index in dkms.conf so records stay contiguous when
  modules are version-gated out (fixes "No BUILT_MODULE_NAME for record #N").

* Thu Jul 09 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617git0d5ba31-12
- Add the missing gc5035 sensor module to dkms.conf.

* Tue Jul 07 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617git0d5ba31-11
- Adjust version in dkms file.

* Tue Jul 07 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617git0d5ba31-10
- Use patched project's dkms file for proper detection.

* Tue Jul 07 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617git0d5ba31-9
- Do not ship ov02c10/ov02e10 sensors.

* Tue Jul 07 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617git0d5ba31-8
- Update dkms.conf file, add missing gc5035 module.

* Mon Jul 06 2026 Simone Caronni <negativo17@gmail.com> - 0^20260617git0d5ba31-6
- Update to latest snapshot.
- Use proper snapshot format.

* Fri Jun 27 2025 Simone Caronni <negativo17@gmail.com> - 0.1~20250627git9bff736-5
- Update to latest snapshot.

* Tue May 13 2025 Simone Caronni <negativo17@gmail.com> - 0.1~20250508git1a884d5-4
- Switch again to intel tree, now that is up to date.
- Do not bunlde usbio-drivers.
- Patch original dkms.conf file and pre-apply patch.

* Sat Feb 15 2025 Simone Caronni <negativo17@gmail.com> - 0.0^20250215git40f5283-3
- Update to latest snapshot.

* Fri Feb 07 2025 Simone Caronni <negativo17@gmail.com> - 0.0^20250205git032c59c-2
- Update to latest snapshot.
- Simplify DKMS configuration.

* Tue Jan 21 2025 Simone Caronni <negativo17@gmail.com> - 0.0^20250119gitf2a1b54-1
- Use recent packaging guidelines for snapshots.
- Switch again to jwrdegoede's fork.

* Mon Nov 11 2024 Simone Caronni <negativo17@gmail.com> - 0-6.20241030git19c1ded
- Update to latest snapshot.

* Sun Oct 27 2024 Simone Caronni <negativo17@gmail.com> - 0-5.20241012gitc6f2924
- Update to latest Intel snapshot.

* Tue Jun 18 2024 Simone Caronni <negativo17@gmail.com> - 0-4.20240618gitbef7b04
- Switch to jwrdegoede's fork for contributions.

* Wed Jun 05 2024 Simone Caronni <negativo17@gmail.com> - 0-3.20240605git404740a
- Update to latest snapshot.

* Mon May 13 2024 Simone Caronni <negativo17@gmail.com> - 0-2.20240509git6fcc4c5
- Patch 0 merged upstream.

* Mon May 06 2024 Simone Caronni <negativo17@gmail.com> - 0-1.20240418git71e0c69
- First build.
