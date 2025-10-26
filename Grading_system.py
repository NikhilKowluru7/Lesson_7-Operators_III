mark1 = int(input("Enter the marks you got for maths: "))
mark2 = int(input("Enter the marks you got for english: "))
mark3 = int(input("Enter the marks you got for chemistry: "))
mark4 = int(input("Enter the marks you got for biology: "))
mark5 = int(input("Enter the marks you got for physics: "))
total = mark1+mark2+mark3+mark4+mark5
avg = total/5
print("Your total marks is,",total)
print("Your percentage is",avg)
if avg>=91:
    print("You got grade 9!")
elif avg>=81:
    print("You got grade 8")
elif avg>=71:
    print("You got grade 7!")
elif avg>=61:
    print("You got grade 6!")
elif avg>51:
    print("You got grade 5")
else:
    print("You failed!") 