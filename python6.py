test = "hello" 
freq = {}

for char in test:
    if char in freq:
        freq[char] +=1
    else:
     freq[char]=1