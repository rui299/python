print("Enter Mark Obtained in 4 Subjects: ")
math = int(input("math :"))
english = int(input("english : "))
science = int(input("science :"))
chinese = int(input("chinese:"))

sum = math+english+science+chinese
print("sum = ",sum)

perc = (sum/400)*100
print("Percentage Mark = ", perc)