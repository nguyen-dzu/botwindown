[Setup]
AppName=BotWindown
AppVersion=1.0.0
AppPublisher=BotWindown
DefaultDirName={autopf}\BotWindown
DefaultGroupName=BotWindown
UninstallDisplayIcon={app}\BotWindown.exe
OutputDir=installer_output
OutputBaseFilename=BotWindown_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
SetupIconFile=assets\sprites\walk_1.ico

[Files]
Source: "dist\BotWindown\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs

[Icons]
Name: "{group}\BotWindown"; Filename: "{app}\BotWindown.exe"
Name: "{group}\Uninstall BotWindown"; Filename: "{uninstallexe}"
Name: "{autodesktop}\BotWindown"; Filename: "{app}\BotWindown.exe"; Tasks: desktopicon
Name: "{autostartup}\BotWindown"; Filename: "{app}\BotWindown.exe"; Tasks: startupicon

[Tasks]
Name: "desktopicon"; Description: "Tạo shortcut trên Desktop"; GroupDescription: "Tùy chọn:"; Flags: checked
Name: "startupicon"; Description: "Tự khởi động cùng Windows"; GroupDescription: "Tùy chọn:"

[Run]
Filename: "{app}\BotWindown.exe"; Description: "Chạy BotWindown ngay"; Flags: nowait postinstall skipifsilent
