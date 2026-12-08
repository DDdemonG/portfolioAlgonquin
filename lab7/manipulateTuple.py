tupleA = (1, "Python", 3, "Pycharm", 5)
listA = list(tupleA) # turn the tuple into a list
listA.remove(3) # remove an element from the list
tupleA = tuple(listA) # turn the list into a new tuple
print(tupleA) # new tuple (1, "Python", "Pycharm", 5)
