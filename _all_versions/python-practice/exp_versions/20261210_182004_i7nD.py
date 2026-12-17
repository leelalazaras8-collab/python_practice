sample = int(input("enter the n value :"))
print(sample)


result = []

 
for i in range( 1, sample +1):
       
    if i%3 == 0 and i%5 == 0 :
        result.append("fizzbuzz")

    elif i%3 == 0 :
        result.append("fizz")

    elif i%5 == 0 :
        result.append("buzz")

    else :
        result.append(i)
        
print(result)            