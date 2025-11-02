import random
BET = 500 #Amount betting


dice1 = [i for i in range(1,7)]
dice2 = dice1[:]


def show_choice():
    print("1. Less than 7\n2. More than 7\n3. Exact 7\n4. Exit")


def get_choice():
    while True:
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Enter correct value.")
            continue
    
        if 0<choice<5:  
            if choice<4:
                return int(choice)
            if choice ==4:
                return False
        
        else:
            print("Enter correct value.")
            continue        
          
 
def get_sum():
    num1 = random.choice(dice1)
    num2 = random.choice(dice2)
    return num1 + num2 
    
    
def check(choice,sum):
    global BET
    if choice == 1:
        if sum<7:

            return BET 
        else:
            return -BET
    elif choice == 2:
        if sum>7:
            return BET
        else:
            return -BET
    elif choice ==3:
        if sum ==7:
            return (BET * 3)
        else:
            return -BET 

    
def game(score):
    choice = get_choice()

    if choice:
        sum = get_sum()
        print(f'Sum: {sum}')
        score += check(int(choice),sum)
        print(f"Score: {score}")
        return score, True
        
    else:

        return score, False

    
def main():

    show_choice()
    play = True
    score = 0
    while play:
        
        score , play = game(score)
        
    print("Thank-you for playing.")
    

main()