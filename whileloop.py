# i=0 
# while i < 5:
#     print(i)
#     i=i+1

# i=0 
# while i in range(5):  
#     print(i)
#     i+=1

# i=0
# while True:
#     print(i)
#     i+=1
#     if i+=1:


# #1
# while True:
#     age = int(input('please enter your age: '))
#     if age < 18:
#         print('you are a minor')
#     elif age >= 18 and age < 60:
#         print('you are an adult')
#     elif age >= 60:
#         print('you are a senior citizen')
#     user_input = input('do you want to continue: ')  
#     if user_input == 'no':
#         break


# #2
# while True:
#     vehicle = input('enter name of vehicle:')
#     if vehicle != 'bus':
#         print('waiting')
#     else:
#         print('wait is over')
#         break    

# ratings = ['4','9+','12+','17+','4+','9+','17+','12+','4+','17+']
# content_ratings = {}
# for i in ratings:
#     if i in content_ratings:
#         content_ratings[i] += 1
#     else:
#         content_ratings[i] = 1
#         print(content_ratings)

# for i in ratings:
#     content_ratings[i] = content_ratings.get(i, 0) + 1
# print(content_ratings)

# i=0
# for i in range(len(ratings)):
#     content_ratings[ratings[i]] = content_ratings.get(ratings[i], 0) + 1
#     i+=1
# print(content_ratings)

# i=0
# while i < len(ratings):
#     content_ratings[ratings[i]] = content_ratings.get(ratings[i], 0) + 1
#     i+=1
# print(content_ratings)

# #4
# import random
# number = random.randint(1,10)
# attempts = 0
# print('guess a number between 1 tp 10')
# while True:
#     guess = input('enter your guess: ')
#     if not guess.isdigit():
#         print("Please enter a valid number.")
#         continue
    
#     guess = int(guess)
#     attempts += 1
    
#     if guess < number:
#         print("Guess higher!")
#     elif guess > number:
#         print("Guess lower!")
#     else:
#         print(f"Correct! The number was {number}.")
#         print(f"It took you {attempts} attempts.")

# #5
# correct_username = "admin"
# correct_password = "1234"

# attempts = 0
# max_attempts = 3

# while attempts < max_attempts:
#     username = input("Enter username: ")
#     password = input("Enter password: ")

#     if username == correct_username and password == correct_password:
#         print("Login successful")
#         break
#     else:
#         attempts += 1
#         if attempts < max_attempts:
#             print("Invalid credentials, try again.")
#         else:
#             print("too many failed attempts")


#6
#6
import random
print('type exit to stop' )
while True:
    num1 = random.randint(1,30)
    num2 = random.randint(1,30)
    equation = num1 * num2
    while True:
        user_input = input(f'what is {num1}*{num2}')   
        if user_input.lower() == "exit":
            print("Quiz ended")
            exit()  
        
        if user_input.isdigit():
            if int(user_input) == equation:
                print(" Correct")
                break  
            else:
                print(" Incorrect, try again.")
        else:
            print("Please enter a valid number or 'exit'.")


#7



            
            


