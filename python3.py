test = "level"
reversed_test = ""

for char in test :
    reversed_test = char + reversed_test
   
if test == reversed_test:
     print("palindrome")
else:
     print(" not palindrome")
     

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