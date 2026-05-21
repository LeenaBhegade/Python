from __future__ import print_function
import string
import random
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import pendo_track

letters = [letter for letter in string.ascii_letters]
digits = [digit for digit in string.digits]
symbols = [symbol for symbol in string.punctuation]
chars = letters + digits + symbols
random.shuffle(chars)

min_length = 8
max_length = 16
password = ''.join(random.choice(chars) for x in range(random.randint(min_length, max_length)))

pendo_track.track("password_generated", {
    "password_length": len(password),
    "includes_uppercase": any(c in string.ascii_uppercase for c in password),
    "includes_lowercase": any(c in string.ascii_lowercase for c in password),
    "includes_digits": any(c in string.digits for c in password),
    "includes_special": any(c in string.punctuation for c in password)
})

print('Password: ' + password)
print('[ If you are thinking of using this passsword, You better save it. ]')


# ALTERNATIVE METHODS  
# ctbi= characters that must be in password
# i= how many letters or characters the password length will be 
def password_generator(ctbi, i):
  # Password generator = full boot with random_number, random_letters, and random_character FUNCTIONS
  pass  # Put your code here...


def random_number(ctbi, i):
  pass  # Put your code here...


def random_letters(ctbi, i):
  pass  # Put your code here...


def random_characters(ctbi, i):
  pass  # Put your code here...
