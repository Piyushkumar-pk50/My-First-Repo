# x=int(input("enter your first number"))
# y=int(input("enter your second number"))
# sum=x+y
# difference=x-y
# product=x*y
# quotient=x/y
# print(sum)
# print(difference)
# print(product)
# print(quotient)
# x=int(input("enter your number"))
# if x%2==0 and x>0:
#    print("Entered number is even and positive")

# elif x%2!=0 and x>0:
#    print("entered number is odd  and positive")
# elif x<0 and x%2!=0:
#    print("entered number is negative ineteger and odd integer ")
# elif x<0 and x%2==0:
#    print("entered no. os negative and odd integer")
# else:
#    print("entered no. is zero")
# l=[2,5,7,9]
# print(sum(l))
# print(max(l))
# print(min(l))
# l.append(20)
# print(l)
# name=input("enter your name")

# print(name.upper())
# x= name.count("e")
# print(x)
# first_two=name[:2]
# last_two=name[-2:]
# print(first_two)
# print(last_two)
# digits = input("Enter last 4 digits: ")

# if len(digits) == 4 and digits.isdigit():
#     # convert each character into integer and make a tuple
#     digit_tuple = tuple(int(d) for d in digits)

#     total = sum(digit_tuple)
#     average = total / 4

#     print("Tuple:", digit_tuple)
#     print("Sum:", total)
#     print("Average:", average)
# else:
#     print("Invalid input. Please enter exactly 4 digits.")
# Fibonacci series between 0 to 50

a, b = 0, 1

print("Fibonacci series between 0 and 50:")

while a <= 50:
    print(a, end=" ")
    a, b = b, a + b


