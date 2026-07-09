""" 
Project : Google Workspace Access Analyzer
Description : Analyze Google Workspace user groups and generate an access report.
Author: Kuldeep Girase
"""
engineering = {
    "Kuldeep",
    "Bhushan",
    "Shital",
    "Sagar",
    "Divya"
}

hr = {
    "Divya",
    "Pramod",
    "Priyanka"
}

vpn_users = {
    "Kuldeep",
    "Bhushan",
    "Pramod"
}

licensed_users = {
    "Kuldeep",
    "Bhushan",
    "Pramod",
    "Shital",
    "Divya"
}

terminated_users = {
    "Sagar"
}

# Task 1: Generate a list of all unique users.
all_users = engineering.union(hr, vpn_users, licensed_users, terminated_users)
print(f"All Unique Users: {all_users}")

# Task 2: Generate a list of users who belong to both Engineering and VPN.
common_eng_vpn_users = engineering.intersection(vpn_users)
print(f"Common Engineering and VPN Users: {common_eng_vpn_users}")

# Task 3: Generate a list of active engineering users, remove terminated users.
active_engineering_users = engineering.difference(terminated_users)
print("Active Engineering Users: ", active_engineering_users)

# Task 4: Verify whether all VPN users have licenses
all_vpn_users_licensed = vpn_users.issubset(licensed_users)
print("All VPN users are licensed: ", all_vpn_users_licensed)

# Task 5: Verify whether HR and Terminated users have any common members.
hr_terminated_separate = hr.isdisjoint(terminated_users)
print("HR and Terminated users are completely separate: ", hr_terminated_separate)


print("\n==================================")
print("Google Workspace Access Report")
print("==================================")
unique_users = engineering.union(hr, vpn_users, licensed_users, terminated_users) 
print("Total Unique Users: ", len(unique_users))
print("Engineering Users: ", len(engineering))
print("HR Users: ", len(hr))
print("VPN Users: ", len(vpn_users))
print("Licensed Users: ", len(licensed_users))
print("Terminated Users: ", len(terminated_users))
print("\n=================================")