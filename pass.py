import random 
import string 

def genrate_pass(length = 8, use_symbols = True ):
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation if use_symbols else ''

    all_chart = letters + digits + symbols
    password = ''.join(random.choice(all_chart) for _ in range(length))
    return password 

print ("genrate_pass:", genrate_pass(12, True))
