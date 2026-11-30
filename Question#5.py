# Task 5: Find Common Items
# Topics: Lists & Functions
# Write find_common(list_a, list_b) to return unique values that appear in both lists. Do not modify the original
# lists. Test with repeated values

list_a = ["Babar","Mustafa","Ali","Moiz"]
list_b = ["Mustafa","Ali","Asad",'Bilal']
def find_common(list1,list2):
    # for x in range(list1,list2):
    #     if
    common = [item for item in list1 if item in list2]
    return common

result=find_common(list_a,list_b)

print('\n-------------------------------------------------------')

print("List A: ",list_a)
print("List B: ",list_b)
print("Name Which are common in both lists are ",result)
