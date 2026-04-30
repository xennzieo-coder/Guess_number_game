import secrets
secureNumber=secrets.SystemRandom()

while True:
    print("---------Welcome to Our game---------")
    print("Press enter number to play game:>")

    try:
        press=int(input("Enter 1 to read Rule & Guideline :: Press 2 to play game:>"))
    except ValueError:
        print("Invalid input")
        continue
    
    if press == 1:
        print("1:>Age must be grater than 18")
        print("2:>At least to play $100 ")

    elif press == 2:
        urName=input("Enter Your name:>")
        print(f"Welcome to Random Game:{urName}")

        try:
            urAge=int(input("Enter your Age:>"))
        except ValueError:
            print("Ivalid age to play a game")
            continue

        if len(urName) > 2 and urAge >17:
            try:
                urMoney=int(input("Enter your Money:>"))
            except ValueError:
                print("Invalid Input")
                continue

            if urMoney >= 100:
                while True:
                    secure_Number=secureNumber.randint(10,99)
                    print(f"Your Money is:>{urMoney}")

                    try:
                        inputMoney=int(input("Enter Money to play game:>"))
                        intNumber=int(input("Enter Your Number(10-99):>"))
                    except ValueError:
                        print("Invalid Input!")
                        continue

                    if intNumber==secure_Number:
                        print(f"You win...Luckey Number is:>{secure_Number}")
                        urMoney += inputMoney
                        print(f"Your total Money is :>{urMoney}")
                    else:
                        print(f"You lose.....Luckey Number is{secure_Number}")
                        urMoney -= inputMoney
                        print(f"Your Total Money is:>{urMoney}")

                    if urMoney < 100:
                        print("You dont have enough to play game")
                        break
            else:
                print("At least 100 to play game")
        else:
            print("Access denied: Name must be longer than 2 characters and age must be 18+.")
    else:
        print("Invalid Choice You can choice 1 or 2 ")  





    