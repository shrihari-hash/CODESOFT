import random
letters = ['a','b','c','d','e','f','g','h',
           'i','j','k','l','m','n','o','p',
           'q','r','s','t','u','v','w','x','y','z']
number = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','@','#','$','%','&']
print("Welcome to password generator:")
n_letters = int(input("How many letter you want in your password:"))
n_numbers = int(input("How many number you want in your password:"))
n_symbols = int(input("How many symbol you want in your password:"))
password_list = []
for i in range(1,n_letters+1):
    char = random.choice(letters)
    password_list = password_list+[char]
for j in range(1,n_numbers+1):
    char = random.choice(number)
    password_list = password_list+[char]
for k in range(1,n_symbols+1):
    char = random.choice(symbols)
    password_list= password_list+[char ]

print("Password lisi-",password_list)
random.shuffle(password_list)
print("shuffled password-",password_list)
password=""
for char in password_list:
    password = password+char
print("Your password will be:-",password)

