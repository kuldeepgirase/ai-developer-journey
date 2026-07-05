licensed_users = {
    "Kuldeep",
    "Divya",
    "Jaydeep",
    "Shital",
    "Sagar",
    "Bhushan"
}

vpn_users = {
    "Jaydeep",
    "Kuldeep",
    "Bhushan",
} 

# Verify whether all VPN users have a software license

print("All VPN users have software licenses:", licensed_users.issuperset(vpn_users))