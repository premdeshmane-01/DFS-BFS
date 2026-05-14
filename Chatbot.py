import random 


def facalitites():
    print(" College Facalities : ")
    print(" - Library ")
    print(" - AICTE LAB ")
    print("Food Canteen")
    print("Conference Hall")


def display_cources():

    while True :
        print(" Courses Avalialble : ")
        print(" - B.Tech")
        print(" - M.Tech")
        print(" - MCA")
        print(" - MBA")
        print(" - PHd")

        choise = int(input("Enter you choise : "))

        if choise == 1:
            print("B. Tech fees is 90000")
            break
        elif choise ==2:
            print("M. Tech fees is 120000")
            break
        elif choise == 3:
            print("MCA fees is 150000")
            break
        elif choise == 4:
            print("MBA fees is 180000")
            break
        elif choise == 5:
            print("PHD fees is 200000")
            break
        else:
            print("Invalid choice")


print(" Welcome to the collec enquiry CAhat bot")

phone = int(input(" Enter the phone number : "))
otp = random.randint(100,999)

print(" OPT send: ", otp)

while True :
    user_otp = int(input("Eneter the otp: "))

    if user_otp == otp :
        print("otp verified : ")
        break
    else: 
        print("wrong otp")

while True:
    print(" MENU ")
    print("\n1. Facalitites")
    print("2. Corses")
    print("3.Exit")

    op = int(input("enter your option : "))

    if op == 1:
        facalitites()

    elif op == 2 :
        display_cources()

    elif op == 3:
        print("Thank you for visiting ")
        break
    else :
        print("invalid choice")



    