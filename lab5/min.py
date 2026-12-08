def minimum(some_list):
    a = some_list[0]
    for x in range(1, len(some_list)):
        if some_list[x] < a:
            a = some_list[x]
    return a

b = minimum([99,2,3,4,5,6,-13,8,9])
print(b)