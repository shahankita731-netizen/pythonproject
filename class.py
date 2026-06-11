ratings = ['4','9+','12+','17+','4+','9+','17+','12+','4+','17+']
content_ratings = {}
for rating in ratings:
    if rating in content_ratings:
        content_ratings[rating] += 1
    else:
        content_ratings[rating] = 1
        print(content_ratings)

 
secure_password = 'abc123'        
attempts = 3

while attempts > 0:
    user_input = input("Enter password: ")
    
    if user_input == secure_password:
        print("Access Granted ")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print(f"Wrong password! You have {attempts} attempt left.")
        else:
            print("Access Denied . Too many failed attempts.")




