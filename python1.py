# n=6
# if n%2==0:
#     print("EVEN")
# else:
#     print("ODD")


# n=25
# if n%5==0 and n%10!=0 :
#     print("Statisfy")
# else:
#     print("Not Statisfy")

# a=4
# b=7
# if a>b:
#     print("a")
# else:
#     print("b")


# a=4
# b=7
# if a<b:
#     print("a")
# else:
#     print("b")

# a=18
# if a%2==0 and a%3==0 and a%6==0:
#     print("statisfy")
# else:
#     print("Not Statisfy")

# a=18
# if a>=18:
#     print("eligible for vote")
# else:
#     print(not eligible)

# maths=40
# physics=36
# chemistry=30
# if maths>=35:
#     print("pass")
#     if physics>=35:
#         print("pass")
#         if chemistry>=35:
#             print("pass")
#         else:
#             print("fail")
#     else:
#         print("fail")
# else:
#     print("fail")

# maths=20
# physics=38
# chemistry=25
# if maths>=35 or physics>=35 or chemistry>=35:
#     print("pass")
# else:
#     print("fail")

# maths=40
# physics=30
# chemistry=36
# count=0
# if maths>=35:
#    count=count+1
#    if physics>=35:
#       count=count+1
#       if chemistry>=35:
#          count=count>=2
#          print("pass")
# else:
#    print("fail")

# a=7
# b=4
# c=9
# if a>b:
#     if a>c:
#         print(a)
#     else:
#         print(c)
# else:
#     if b>c:
#         print(b)
#     else:
#         print(c)


# a=7
# b=4
# c=9
# if a<b:
#     if a<c:
#         print(a)
#     else:
#         print(c)
# else:
#     if b<c:
#         print(b)
#     else:
#         print(c)

# number=49
# n=number**0.5
# if n*n==number:
#     print("perfect square")
# else:
#     print("not perfect square")

# members=17
# if members%5==0:
#     cars=members//5
# else:
#     cars=(members//5)+1
#     print("cars=",cars)

# A = 10 
# B = 25 
# C = 78 
# if (A>B) and (A<C) :
#      print("second Larg is", A) 
# elif (B>A) and (B<C): 
#     print ("second larg is",B) 
# else:
#       print("second larg is",C)

n=2024
if n%4==0 and n%100!=0 or n%400==0:
    print("leap year")
else:
    print("not leap year")