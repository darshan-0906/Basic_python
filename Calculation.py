#WAP to accept three paper marks and claculete total , percentage and if percetange is greater then or equal to 60 so he/she is eligible for placement drive
scie=int(input("Enter the marks of scie: "))
math=int(input("Enter the marks of math:"))
eng=int(input("Enter the marks of eng: "))
total=scie+math+eng
perc=total/3.0
print("Total marks:",total)
print("Percentage : ",perc)
if perc>=60:
    print("Eligible for placement drive")
else : 
    print("not eligible")