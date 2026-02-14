import random
import string

def generate_password(minlength):
    if minlength<4:
        raise ValueError("Minimum Length should be at leadt 4")
    password=[1,2,3,4]
    uppercase=string.ascii_uppercase
    lowercase=string.ascii_lowercase
    digits=string.digits
    special_characters=string.punctuation
    all_characters=uppercase+lowercase+digits+special_characters
    password[0:4]=[random.choice(uppercase),random.choice(lowercase),random.choice(digits),random.choice(special_characters)]
    for i in range(minlength-4):
        password.append(random.choice(all_characters))
    random.shuffle(password)
    return ''.join(password)

try:
    minlength=int(input("Enter the minimum length of the password:"))
    print(generate_password(minlength))
except ValueError:
    print("Invalid Input")
        





    


    
