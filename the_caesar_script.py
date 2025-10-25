# A script that performs the Caesar cipher without unnecessary words
from string import ascii_lowercase, ascii_uppercase

RUS_LOW = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
RUS_UP = RUS_LOW.upper()


#The function cleans the string of all non-letter characters
def clean_text(phrase: str) -> str:
    return ''.join([letter for letter in phrase if letter.isalpha()])


# A function that performs an offset for a character. The character, the offset index are supplied and alphabet
def cipher(alpha: str, change: int, alphabet: str) -> str:
    return alphabet[(alphabet.find(alpha) + change) % len(alphabet)]


# The basic mechanism of the Caesar cipher. !To decrypt, enter the key with a minus sign!
def caesar() -> str:
    text = clean_text(input()).upper()
    key = int(input())
    
    cipher_text = ''
    
    for char in text:
        if char in ascii_lowercase:
            cipher_text += cipher(char, key, ascii_lowercase)
        elif char in RUS_LOW:
            cipher_text += cipher(char, key, RUS_LOW)
        elif char in ascii_uppercase:
            cipher_text += cipher(char, key, ascii_uppercase)
        elif char in RUS_UP:
            cipher_text += cipher(char, key, RUS_UP)
        else:
            return f'{char} - The language is not recognized'
    
    return cipher_text



print(caesar())
