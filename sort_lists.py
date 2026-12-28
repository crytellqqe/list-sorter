def del_bool_from_list(list_):
    i = 0
    while i < len(list_):
        if type(list_[i]) == bool:
            list_.pop(i)
        else:
            i += 1

    return "all bool deleted from list"

eggs = [100, "egg", True, 20.5, "dick", False, True, 20, "hvh"]

print(del_bool_from_list(eggs))
print(eggs)