import random
import string
def password_generate(length,up_case,low_case,spe_case,digit_num):
    character=""
    if up_case:
        character+=string.ascii_uppercase
    if low_case:
        character+=string.ascii_lowercase
    if spe_case:
        character+=string.punctuation
    if digit_num:
        character+=string.digits
    if character=="":
        return "Please select at least one character type !!"
    password=""
    for i in range(length):
        password+=random.choice(character)
    return password

def check_strength(password):
    uppercase1=any(char.isupper() for char in password)
    lowercase2=any(char.islower() for char in password)
    special3=any(char in string.punctuation for char in password)
    digit4=any(char.isdigit() for char in password)
    score=0
    if len(password)>=8:
        score+=1
    if uppercase1:
        score+=1
    if lowercase2:
        score+=1
    if special3:
        score+=1
    if digit4:
        score+=1
    if score<=2:
        strength="Your Password is Weak"
    elif score<=4:
        strength="Your Password is Medium"
    else:
        strength="Strong"
    return strength,score

while True:
    print("\n======= PASSWORD GENERATOR & STRENGTH CHECKER =======")
    print("1. Generate Password")
    print("2. Check Password Strength")
    print("3. Exit")
    choice=input("Enter Your Choice:")

    if choice=="1":
        length=int(input("Enter Password Length:"))
        print("\n Select Character Types")
        upper=input("Include Uppercase Letters ? (y/n):").lower()=="y"
        lower=input("Include Lowercase Letters ? (y/n):").lower()=="y"
        digits=input("Include Numbers ? (y/n):").lower()=="y"
        special=input("Include Special Characters ? (y/n):").lower()=="y"
        password=password_generate(length,upper,lower,special,digits)
        print("\n Generated Password:",password)
        strength,score=check_strength(password)
        print("Password Strength:",strength)
        print("Security Score:",score,"/5")
    
    elif choice=="2":
        password=input("Enter Your Password:")
        strength,score=check_strength(password)
        print("\n Password Strength:",strength)
        print("Security Score:",score,"/5")
    
    elif choice=="3":
        print("Program Closed Successfully ...")
        break

    else:
        print("Invalid Choice !!")
