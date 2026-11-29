# ask 4: Separate Names by Length
# Topics: Lists, Loops & Functions
# Write group_names(names) to separate a list of names into two lists: names shorter than 5 characters and
# names with 5 or more characters. Return both lists in their original order.


# nameList=[]
# longName=[]
# shortName=[]
# userNameInput=int(input("Tell how many name you want in a list: "))

# for i in range(userNameInput):
#     value=i+1
#     name=input(f"Enter user {value}: ").capitalize()
#     nameList.append(name)

# def name_group(name):
#     if len(name)>=5:
#         longName.append(name)
#     else:
#         shortName.append(name)

#     return(shortName,longName)

# name_group(name)

# print("\n============================================")
# print("Name list= ",nameList)
# print("Short Name= ",shortName)
# print("Long Name= ",longName)


def group_names(names):
    longName = []
    shortName = []

    for name in names:
        if len(name) >= 5:
            longName.append(name)
        else:
            shortName.append(name)

    return shortName, longName

nameList = []

userNameInput = int(input("How many names do you want in a list? "))

for i in range(userNameInput):
    value = i + 1
    name = input(f"Enter user {value}: ").capitalize()
    nameList.append(name)


shortName, longName = group_names(nameList)

print("\n============================================")
print("Name List:", nameList)
print("Short Names:", shortName)
print("Long Names:", longName)
