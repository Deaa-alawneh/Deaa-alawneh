numbers = [30 , 73 , 59 , 14]
first = numbers[0]
second = None
for num in numbers:
    if num > first:
         second = first
         first = num
    elif num != first:
        if second is None or num > second:
            second = num
print(second)
result=[]
for num in numbers:
    if num not result:
     result.append(num)
print(result)