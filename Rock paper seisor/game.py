import random
# a=random.random() for testing


while True:


    Computer=random.choice(["rock","paper","seisor"])
    # print(Computer) for testing also
    # print("Choose 1 for Rock\nChoose 2 for paper\nChoose 3 for Seisor ")
    user=input("Enter the move you want to give: ").lower().strip()
    if user=="exit":
        print("Thanks for playing")
        break

    if user not in["rock","paper","seisor"]:
        print("Invalid input")
        continue
    
    print("Computer Choose: ",Computer)

    

    if user==Computer :
        print("Both are same ,Its a Tie ")

    elif user=="rock" :
        if Computer=="seisor":
            print("User wins")
        else:
            print("Computer wins")

    elif user=="paper" :
        if Computer=="rock":
            print("User wins")
        else:
            print("Computer wins")
    elif user=="seisor" :
        if Computer=="paper":
            print("User wins")
        else:
            print("Computer wins")
    
    

