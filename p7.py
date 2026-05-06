num1=[3,4,5,6]
num2=[7,4,9,10]
common=[]
for a in num1:
    if a in num2:
        common .append(a)
print(common)