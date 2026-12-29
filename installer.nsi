Unicode true
Name "NEXA"
OutFile "dist\NEXA-Setup.exe"
InstallDir "$LOCALAPPDATA\Kiyubi\NEXA"
RequestExecutionLevel user
Page directory
Page instfiles
UninstPage uninstConfirm
UninstPage instfiles
Section
  SetOutPath "$INSTDIR"
  File "dist\NEXA.exe"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  CreateDirectory "$SMPROGRAMS\Kiyubi"
  CreateShortcut "$SMPROGRAMS\Kiyubi\NEXA.lnk" "$INSTDIR\NEXA.exe"
SectionEnd
Section "Uninstall"
  Delete "$SMPROGRAMS\Kiyubi\NEXA.lnk"
  Delete "$INSTDIR\NEXA.exe"
  Delete "$INSTDIR\Uninstall.exe"
  RMDir "$INSTDIR"
SectionEnd
