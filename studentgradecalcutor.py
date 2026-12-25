print("Enter your grade for each one: ")
math = int(input("Maths :"))
sciences = int(input("Sciences:"))
english = int(input("English:"))


sum = math+english+sciences
print("sum = ",sum)

perc = (sum/300)*100
print("Percentage Mark = ", perc)

if (sum >= 90 ):
    print("A+ ")

elif (80 >= sum <=89 ):
    print("A")

elif (70 >= sum <=79 ):
    print("B")

elif (50 >= sum <= 69 ):
    print("C")

elif (36 >= sum <50 ):
    print("D")

else:
    print("You failed!!!")
