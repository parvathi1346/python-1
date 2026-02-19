# print("hello parvathi")
# name = "parvathi devi"
# reversed_name = name[::-1]
# print("Original Name:", name)
# print("Reversed Name:", reversed_name)
# apple="fruit"
# print(apple)
# _apple=10
# print(_apple)


# DATATYPE
# int,float,str,bool 

# birth=int(input("birth year:"))
# year=int(input("future year:"))
# print("you will be",year-birth-1,"or",year-birth)

# current_age=19
# max_age=80
# per_day=2
# total=(max_age-current_age)+635+per_day
# print("you will need",total,"to last you until the ripe old age of",max_age)

# age=19
# max_age=80
# per_day=3
# total=(max_age-age)+365+per_day
# print("you will drink",total,"liters of water by age",max_age)

# distance=150
# mileage=15
# petrol=100
# print("liters of fuel needed",(distance/mileage))
# print("totel fuel cost for the trip is:",(distance/mileage)*petrol)

# daily=1.5
# days=30
# total=daily+days
# print("you use",total,"GB of data per month")

# age=19
# days=age*365
# print("you are approximately",days,"days old")

# price=1000
# disc=20
# final=price-(price*disc/100)
# print("final price after disc",final)

# X=int(input("enter the value:"))
# Y=int(input("enter the value:"))
# if X==Y:
#     print(X,"and",Y,"are equal")
# elif X>Y:
#     print(X,"greater than",Y)
# else:
#     print(X,"less than",Y)

# string=input("enter string")
# if string=="a" or string=="i" or string=="o" or string=="u":
#     print("vowel")
# else:
#     print("consonant")

# marks=int(input())
# if marks>100:
#     print("invalid input")
# elif marks>=90:
#     print("A")
# elif marks>=80:
#     print("B")
# elif marks>=70:
#     print("C")
# elif marks>=60:
#     print("D")
# elif marks>=50:
#     print("E")
# else:
#     print("F")

# x=float(input())
# y=float(input())
# d=y+12-x
# print(("profit")if d>0 else "loss"+":Rs.{:.2f}".format(abs(d)))

# student=input()
# tuition=float(input())
# hostel=float(input())
# total=tuition+hostel
# print("the fees to be paid by the student is Rs.{:.2f}".format(total))

# age=int(input())
# show=input().lower()
# if age<13:
#     price=100
# elif age>=60:
#     price=120
# else:
#     price=150
#     if show=="morning":
#         price*=0.9
#         print("ticket price:",price)

# sum=0
# for i in range(1,100,2):
#     print(i)
#     sum=i+sum
#     print(sum)

# sum = 0
# for i in range(2, 100, 2):
#     print(i)
#     sum = i + sum
#     print(sum)

# for i in range(1, 11):
#     print("5 x", i, "=", 5 * i)

# total = 0
# for i in range(1, 6):
#     mark = int(input(f"Enter mark for subject {i}: "))
#     total += mark
# average = total / 5
# print("Total marks =", total)
# print("Average marks =", average)

# for i in range(1, 6):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# for i in range(5,0,-1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# sum = 0
# i = 1
# while i < 100:
#     print(i)
#     sum = sum + i
#     print(sum)
#     i+=2

# sum = 0
# i = 2
# while i < 100:
#     print(i)
#     sum = sum + i
#     print(sum)
#     i += 2

# i = 1
# while i <= 10:
#     print("5 x", i, "=", 5 * i)
#     i += 1

# total = 0
# i = 1
# while i <= 5:
#     mark = int(input(f"Enter mark for subject {i}: "))
#     total += mark
#     i += 1
# average = total / 5
# print("Total marks =", total)
# print("Average marks =", average)

# i = 1
# while i <= 5:
#     j = 1
#     while j <= i:
#         print("*", end=" ")
#         j += 1
#     print()
#     i += 1

# i = 5
# while i >= 1:
#     j = 1
#     while j <= i:
#         print("*", end=" ")
#         j += 1
#     print()
#     i -= 1

# totel_seats=5
# seat_number=1
# while seat_number<=totel_seats:
#     name=input("enter passenger name:")
#     print("seat",seat_number,"booked for",name)
#     print()
#     seat_number+=1
#     print("all seats are booked!")


n = 10
a = 0
b = 1
print("Fibonacci Series:")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

