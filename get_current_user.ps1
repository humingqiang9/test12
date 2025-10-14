# PowerShell script to get current user information
$currentUser = [System.Security.Principal.WindowsIdentity]::GetCurrent()
$currentUserContext = [System.Security.Principal.WindowsPrincipal]::new($currentUser)

Write-Output "当前用户名: $($currentUser.Name)"
Write-Output "用户主体名称: $($currentUser.User)"
Write-Output "是否为管理员: $($currentUserContext.IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator))"