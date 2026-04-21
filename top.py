number = int(input("input a number:"))

digit = len(str(number))

res = 0
temp = number
while temp > 0:
    dg = temp % 10
    res += dg ** digit
    temp //= 10

if number == res:
   print(number,"is an armstrong number")  
else:
    print(number,"is not an armstrong number")   