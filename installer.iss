# SharePoint Video Downloader Installer
# Creates a professional installer using Inno Setup

[Setup]
AppName=SharePoint Video Downloader
AppVersion=1.0
AppPublisher=SharePoint Tools
AppPublisherURL=https://github.com/your-repo
AppSupportURL=https://github.com/your-repo/issues
AppUpdatesURL=https://github.com/your-repo/releases
DefaultDirName={autopf}\SharePoint Video Downloader
DefaultGroupName=SharePoint Video Downloader
AllowNoIcons=yes
LicenseFile=LICENSE.txt
OutputDir=installer
OutputBaseFilename=SharePointVideoDownloaderSetup
SetupIconFile=icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "quicklaunchicon"; Description: "{cm:CreateQuickLaunchIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked; OnlyBelowVersion: 6.1; Check: not IsAdminInstallMode

[Files]
Source: "dist\SharePoint_Video_Downloader.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "config.json"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "QUICK_START.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "requirements.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\SharePoint Video Downloader"; Filename: "{app}\SharePoint_Video_Downloader.exe"
Name: "{group}\{cm:UninstallProgram,SharePoint Video Downloader}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\SharePoint Video Downloader"; Filename: "{app}\SharePoint_Video_Downloader.exe"; Tasks: desktopicon
Name: "{userappdata}\Microsoft\Internet Explorer\Quick Launch\SharePoint Video Downloader"; Filename: "{app}\SharePoint_Video_Downloader.exe"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\SharePoint_Video_Downloader.exe"; Description: "{cm:LaunchProgram,SharePoint Video Downloader}"; Flags: nowait postinstall skipifsilent

[Code]
function InitializeSetup(): Boolean;
begin
  Result := True;
  // Check if Chrome is installed
  if not RegKeyExists(HKEY_LOCAL_MACHINE, 'SOFTWARE\Google\Chrome\Application') then
  begin
    if MsgBox('Google Chrome is required for this application to work properly.' + #13#10 + 
              'Would you like to download Chrome now?', mbConfirmation, MB_YESNO) = IDYES then
    begin
      ShellExec('open', 'https://www.google.com/chrome/', '', '', SW_SHOWNORMAL, ewNoWait, ErrorCode);
    end;
  end;
end;
