import random

while True:
    print("Welcome to BlackJack")
    
    total = 0
    dealer_total = 0
    while total < 21:
        print("Your first total is ")
        random_choice = random.randint(1,11)
        total += random_choice
        random_choice = random.randint(1,11)
        total += random_choice
        print(total)
        print("One of my values is ")
        random_choice = random.randint(1,11)
        dealer_total += random_choice
        dealer_reveal = dealer_total
        print(dealer_reveal)
        random_choice = random.randint(1,11)
        dealer_total += random_choice
        
        
        while (total < 21):
            user_choice = input("Type h for hit and s for stand ")
            if(user_choice == "h"):
                random_choice = random.randint(1,11)
                total += random_choice
                print("Your new total is")
                print(total)
            elif(user_choice == "s"):
                print("Okay")
                break
        if(user_choice == "s"):
            break
    while(dealer_total <= total):
        random_choice = random.randint(1,11)
        dealer_total += random_choice
    if(total > 21):
        print("YOU LOSE L LOSER "+str(total))
    elif(dealer_total > 21):
        print("YOU WIN WITH A VALUE OF " + str(total) + " I HAD " + str(dealer_total))
    elif(dealer_total == 21 and total == 21):
        print("TIE, we both had 21")
    elif(dealer_total < 21):
        print("I WIN with a value of " + str(dealer_total) + " you had "+ str(total))
