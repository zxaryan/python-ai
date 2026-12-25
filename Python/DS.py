# List Data Structure - [] @Mutable 
# Methods - 1) Append(value), 2) Insert(index, value), 3) .extend(otherList), 4) .remove(value), 5) pop(index) 6) del mylist[index] 7) mylist.clear() 8) sort()  9) reverse() 10) mylist.copy() 11) count(list)


myList = ["a","d","b", 3, 1]
print(myList[0])
myList[0] = 4
print(myList)
print(type(myList))

# Touple Data Structure - () @Immutable
# Methods - 1) count(), 2) index()

myTouple = (3,6,"2",7,"ap")
print(myTouple[0])
# myTouple[0] = 4 @ImMutable
print(myTouple)
print(type(myTouple))

# Set data structure - @UnOrdered, @Unique - {}
mySet = {"A", "C", "B", 10, 2, "D", 10}
print(mySet)
# mySet[0] = 4  @UnChangeble
print(mySet)
print(type(mySet))

# Dictonary Data Structure - Pair = Keys -> @Unique - {Key : value}

myDict = {"name": "kishan", "RNo" : 401}
print(myDict)
print(type(myDict))