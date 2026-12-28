def del_bool(list_):
    i = 0
    while i < len(list_):
        if type(list_[i]) == bool:
            list_.pop(i)
        else:
            i += 1

    return None

def remove_non_numbers_flatten(list_, bool_=True):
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
                del_bool(inner)
                remove_non_numbers_flatten(inner)
                list_[i:i+1] = inner
                i += len(inner)
            elif type(list_[i]) not in (int, float, bool):
                list_.pop(i)
            else:
                i += 1
        except ValueError:
            list_.pop(i)
                
    return None
                

eggs = [100, "egg", [23, "28.38", "20 abc"], True, None, 20.5, "dick", False, True, "21.03", 20, "hvh", (20, 30, "moms bubs")]

print(eggs), print("")
#del_bool(eggs), print(eggs), print("")
remove_non_numbers_flatten(eggs, bool_=True), print(eggs)