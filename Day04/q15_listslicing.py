#Slicing means Copy the specific elements from existing list and crete new list.
#syntax -> list_name[start : end : step]

skills = ["Java","AWS", "GWS", "SQL", "GIT"]
print(skills[1 : 3]) #['AWS', 'GWS']

#Suppose in Google Admin Console have 5000 users & need to export First 20 uesrs -> users[ : 20], emails[ : 10]

images= [
    "img1",
    "img2",
    "img3",
    "img4",
    "img5"
]

print(images[ : 2])

#Banking
transactions = [
    1002,
    3033,
    700,
    1200,
    25,
    3670
]
print(transactions[-3 : ])

#Netflix

movies = [
    "KGF",
    "PUSHPA",
    "BHIKARI",
    "DILJALE",
    "DUNIYADARI",
    "DHURANDHAR"
]

print(movies[ : 4])
print(movies[4])