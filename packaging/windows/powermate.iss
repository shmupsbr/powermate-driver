; Inno Setup script - built by scripts/package.py
#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif

[Setup]
AppId={{6C1B7A0E-4F2B-4E7C-9C55-0B7D0410A001}
AppName=PowerMate Driver
AppVersion={#AppVersion}
AppPublisher=shmupsbr
AppPublisherURL=https://github.com/shmupsbr/powermate-driver
DefaultDirName={localappdata}\PowerMate Driver
DisableDirPage=yes
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir={#OutDir}
OutputBaseFilename={#OutName}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayName=PowerMate Driver
CloseApplications=force

[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "ptbr"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[CustomMessages]
en.Autostart=Start automatically with Windows
ptbr.Autostart=Iniciar automaticamente com o Windows
en.TestMode=PowerMate test mode
ptbr.TestMode=PowerMate - modo de teste

[Tasks]
Name: "autostart"; Description: "{cm:Autostart}"

[Files]
Source: "{#SrcDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs

[Icons]
Name: "{userstartup}\PowerMate Driver"; Filename: "{app}\powermate-driver.exe"; Tasks: autostart
Name: "{userprograms}\PowerMate Driver\{cm:TestMode}"; Filename: "{app}\powermate-driver-test.exe"; Parameters: "--test"
Name: "{userprograms}\PowerMate Driver\README"; Filename: "{app}\README.md"

[Run]
Filename: "{app}\powermate-driver.exe"; Flags: nowait postinstall skipifsilent; Description: "Start PowerMate Driver"

[UninstallRun]
Filename: "{sys}\taskkill.exe"; Parameters: "/f /im powermate-driver.exe"; Flags: runhidden; RunOnceId: "StopDriver"
