# Returns a new set containing only the common elements from 2 or more set.
# set1.intersection(set2)

# Suppose we have 2 google groups.
group1 = {"Kuldeep", "Bhushan", "Sagar"}
group2 = {"Bhushan", "Shital", "Divya"}

# provide a list of members who present in both google group
members = group1.intersection(group2)
print(members) #{'Bhushan'}

# Suppose 2 AI datasets contains images IDs.

dataset1 = {"img1", "img2", "img4"}
dataset2 = {"img3", "img4", "img5"}

common_images = dataset1.intersection(dataset2)
print(common_images) #{'img4'}