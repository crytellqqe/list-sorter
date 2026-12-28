def del_bool(list_):
    i = 0
    while i < len(list_):
        if type(list_[i]) == bool:
            list_.pop(i)
        else:
            i += 1

    return "all bool deleted from list"

def convert_str(list_):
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
                convert_str(inner)
                list_[i:i+1] = inner
                i += len(inner)
            elif type(list_[i]) not in (int, float):
                list_.pop(i)
            else:
                i += 1
        except ValueError:
            list_.pop(i)
                
    return "all str class deleted from list, all tuple and list unpacked"
                

eggs = [100, "egg", [23, "28.38", "20 abc"], True, None, 20.5, "dick", False, True, "21.03", 20, "hvh", (20, 30, "moms bubs")]

print(eggs)
print("")
print(del_bool(eggs))
print(eggs)
print("")
print(convert_str(eggs))
print(eggs)