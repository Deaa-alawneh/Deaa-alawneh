num = [1,[2,3],4,5]
ret = []
for item in num :
    if type(item)==list:
        for a in item:
            ret.append(a)
        else:
            ret .append(item)
print(ret)