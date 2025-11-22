num = int(input("Please enter a number: "))
temp = num
sum = 0
while temp>0:
    digit= temp%10
    sum += digit**3
    temp //= 10
    print(sum)
if sum == num:
    print(f"{num} is an armstrong number")
else:
    print(f"{num} is not an armstrong number")