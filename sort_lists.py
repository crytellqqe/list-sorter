def del_bool(list_):
    i = 0
    while i < len(list_):
        if type(list_[i]) == bool:
            list_.pop(i)
        else:
            i += 1

    return None

# Remove all values from the list that are not numbers.
# First parameter - your list for removing.
# Second parameter - should be removed bool from the list (default=True).
# Third parameter - whether to create and return a new list (default=False).
# If you set 'new_list=True' - assign a function to a variable.
def remove_non_numbers_flatten(list_, bool_=True, new_list=False):
    if new_list:
        list_new = list_[:]
        remove_non_numbers_flatten(list_new, bool_=bool_, new_list=False)
        return list_new

    if bool_:
        i = 0
        while i < len(list_):
            if type(list_[i]) == bool:
                list_.pop(i)
            else:
                i += 1
        
    i = 0
    while i < len(list_):
        try:
            if type(list_[i]) == str:
                if float(list_[i]) != int(float(list_[i])):
                    list_[i] = float(list_[i])
                else:
                    list_[i] = int(list_[i])
            elif type(list_[i]) in (tuple, list):
                inner = list(list_[i])
                remove_non_numbers_flatten(inner, bool_=bool_)
                list_[i:i+1] = inner
                i += len(inner)
            elif type(list_[i]) not in (int, float, bool):
                list_.pop(i)
            else:
                i += 1
        except ValueError:
            list_.pop(i)
    
    return None
                

eggs = [100, "egg", [23, "28.38", "20 abc"], True, None, 20.5, "dick", False, True, "21.03", 20, "hvh", (20, 30, "moms bubs"), (True, None, 18.2, "20", "shit")]

print(eggs), print("")

del_bool(eggs), print(eggs), print("")
eggs = [100, "egg", [23, "28.38", "20 abc"], True, None, 20.5, "dick", False, True, "21.03", 20, "hvh", (20, 30, "moms bubs"), (True, None, 18.2, "20", "shit")]

new = remove_non_numbers_flatten(eggs, bool_=False, new_list=True)
print(eggs)
print(new), print("")
eggs = [100, "egg", [23, "28.38", "20 abc"], True, None, 20.5, "dick", False, True, "21.03", 20, "hvh", (20, 30, "moms bubs"), (True, None, 18.2, "20", "shit")]

new = remove_non_numbers_flatten(eggs)
print(eggs)
print(new), print("")
eggs = [100, "egg", [23, "28.38", "20 abc"], True, None, 20.5, "dick", False, True, "21.03", 20, "hvh", (20, 30, "moms bubs"), (True, None, 18.2, "20", "shit")]