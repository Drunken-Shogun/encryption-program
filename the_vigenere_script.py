# A script that performs the Vigenere cipher without unnecessary words
from string import ascii_lowercase, ascii_uppercase

RUS_LOW = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
RUS_UP = RUS_LOW.upper()



#The function cleans the string of all non-letter characters
def clean_text(phrase: str) -> str:
    return ''.join([letter for letter in phrase if letter.isalpha()])


# A function that performs an offset for a character. The character, the offset index are supplied and alphabet
def cipher(alpha: str, change: int, alphabet: str) -> str:
    return alphabet[(alphabet.find(alpha) + change) % len(alphabet)]


# The basic mechanism of the Vigenere cipher
def vigenere() -> str:
    text = clean_text(input()).upper()
    key = clean_text(input()).upper()
    key_len = len(key)

    while True:
        answer = input('Do you want to encrypt or decrypt text? (e/d) ').lower()
        if answer in 'encrypt':
            check = 1
            break
        elif answer in 'decrypt':
            check = -1
            break
        else:
            print("Incorrect input, please try again.")

    cipher_text = ''

    for i in range(len(text)):
        if text[i] in ascii_uppercase:
            change = check * ascii_uppercase.find(key[i % key_len])
            cipher_text += cipher(text[i], change, ascii_uppercase)
        elif text[i] in RUS_UP:
            change = check * RUS_UP.find(key[i % key_len])
            cipher_text += cipher(text[i], change, RUS_UP)
        else:
            return f'{text[i]} - The language is not recognized'
        
    return cipher_text



print(vigenere())