import random

n=random.randint(1,3)

comp_choice=""


if(n==1):
    comp_choice="rock"

elif(n==2):
    comp_choice="paper"

elif(n==3):
    comp_choice="scissor"


while True:

    try:

        user_choice=(input("Enter your choice(rock/paper/scissor): "))
      

        if(user_choice =="rock" or user_choice=="paper" or user_choice=="scissor"):

            if(user_choice=="rock" and comp_choice=="scissor"):
                print(f"Your choice '{user_choice}' and computer's choice '{comp_choice}'")
                print("You won the game!!!")
                print("rock breaks the scissor")
                break

            elif(user_choice=="rock" and comp_choice=="rock"):
                print(f"Your choice '{user_choice}' and computer's choice '{comp_choice}'")
                print("GAME TIED!!!")
                print("Please try again!!!")
                
            elif(user_choice=="rock" and comp_choice=="paper"):
                print(f"Your choice '{user_choice}' and computer's choice '{comp_choice}'")
                print("You lost the game!!!Comp won")
                print("Paper covers the rock")




            elif(user_choice=="scissor" and comp_choice=="paper"):
                            print(f"Your choice '{user_choice}' and computer's choice '{comp_choice}'")
                            print("You won the game!!!")
                            print("scissor cuts the paper")
                            break
                
            elif(user_choice=="scissor" and comp_choice=="rock"):
                print(f"Your choice '{user_choice}' and computer's choice '{comp_choice}'")
                print("You lost the game!!! Comp won")
                print("rock breaks the scissor")

            elif(user_choice=="scissor" and comp_choice=="scissor"):
                    print(f"Your choice '{user_choice}' and computer's choice '{comp_choice}'")
                    print("GAME TIED")
                    print("Please try again!!!")




            elif(user_choice=="paper" and comp_choice=="rock"):
                            print(f"Your choice '{user_choice}' and computer's choice '{comp_choice}'")
                            print("You won the game!!!")
                            print("Paper covers the rock")
                            break

            elif(user_choice=="paper" and comp_choice=="paper"):
                    print(f"Your choice '{user_choice}' and computer's choice '{comp_choice}'")
                    print("GAME TIED")
                    print("Please try again!!!")

            elif(user_choice=="paper" and comp_choice=="scissor"):
                    print(f"Your choice '{user_choice}' and computer's choice '{comp_choice}'")
                    print("You lost the game!!! Comp won")
                    print("scissor cuts the paper")
        else:
              print("Invalid input!!!")
                

    except Exception as err:
         print(f"An error occured as {err}")

    



        

        
            





        




