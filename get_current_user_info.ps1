# PowerShell script to get current user information and save to a randomly named file

# Get the current user's information using $env:USERNAME and $env:USERDOMAIN
$userName = $env:USERNAME
$userDomain = $env:USERDOMAIN
$userHome = $env:USERPROFILE

# Create a hashtable to store the information
$userInfo = @{
    UserName = $userName
    UserDomain = $userDomain
    HomeDirectory = $userHome
}

# Convert the hashtable to a string representation
$userInfoString = "Current User Information:`n"
$userInfoString += "Username: $($userInfo.UserName)`n"
$userInfoString += "Domain: $($userInfo.UserDomain)`n"
$userInfoString += "Home Directory: $($userInfo.HomeDirectory)`n"

# Generate a random filename for the output .ps1 file
$randomFileName = "UserInfo_" + (Get-Random -Maximum 10000) + ".ps1"

# Write the user information string to the randomly named file
$userInfoString | Out-File -FilePath $randomFileName -Encoding UTF8

Write-Output "Current user information has been written to $randomFileName"
Write-Output $userInfoString