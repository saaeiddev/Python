
Gender = str(input("Enter Your Gender"))
Age = int(input("Enter Your Age"))
if Gender == "male" and Age >= 18:
    print("You Can Enter")
else:
    print("You Can't Enter")
    
Profession = str(input("Enter Your Profession"))
Work_Experience = int("Enter Your Work Experience")
if Profession == "programmer" and Work_Experience >= 5:
    print("Accept")
else:
    print("Fail")
    
    
First_Name = str(input("Enter Your First Name :"))
Last_Name = str(input("Enter Your Last Name :"))
Full_Name = First_Name + Last_Name
print(f"{First_Name} + \n + {Last_Name}")

