"""
PYTHON CHALLENGE: THE MULTI-STAGE SECURITY CHECK
-----------------------------------------------
Your task is to write the logic for three separate security modules. 
Follow the requirements for each question carefully.
"""

# --- QUESTION 1: THE BASIC GATEKEEPER ---
# 1. Ask for a password input.
# 2. If it's shorter than 6 characters, print "Too Short".
# 3. If it's "123456" OR "password", print "Too Simple".
# 4. Otherwise, print "Validating...".

password = input("Question 1 - Set a password: 14367")
# Write logic here:
password = input('Enter your password :')
if password =<('6 charactors')
    print('too short')
elif = password = (123456) or ('password')
print('Too simple')
else:
print('Validating')

# --- QUESTION 2: THE MULTI-FACTOR SIMULATION ---
# Ask for two inputs: a password AND a "PIN" (as an integer).
# 1. If the password is "Admin" AND the PIN is 9999, print "Superuser Access".
# 2. If the password is "Admin" but the PIN is wrong, print "Invalid PIN".
# 3. If the password is wrong, print "Access Denied".

pwd = input("Question 2 - Enter Password: python")
pin = int(input("Question 2 - Enter 4-digit PIN: 1436 "))
# Write logic here
pwd =input('Enter your password')
pin= int(input('Enter your pin'))
if pwd =='Admin' and pin == 9999
    print=('Superuser access')
    elif pwd == 'Admin' and pin =9999
    print('Invalid')
    else
    print('access denied')

# --- QUESTION 3: THE COMPLEXITY BOSS ---
# Rules for a "Master Password":
# 1. It must be between 10 and 20 characters long.
# 2. It must NOT contain the word "login" (in any case).
# 3. It must start with the character "!" or "@".
#
# If all 3 rules are met, print "Password Robust!".
# If any rule is failed, print "Weakness Detected".

master_pwd = input("Question 3 - Create Master Password: python can be challenging sometimes")
# Write logic here:
length_of = 10<= len(master_pwd)
contain = input('login')
charactor = input('!' and '@')
if length_of and contain and charactor
    print('password robust')
    else print('wealness detected')