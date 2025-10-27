# The basis of a program for encoding/decoding text using the Vigenere cipher and the Caesar cipher in English and Russian

# Declaration of constants used in the code
from string import ascii_lowercase, ascii_uppercase

RUS_LOW = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
RUS_UP = RUS_LOW.upper()


#The function cleans the string of all non-letter characters
def clean_text(phrase: str) -> str:
    return ''.join([letter for letter in phrase if letter.isalpha()])


# A function that performs an offset for a character. The character, the offset index are supplied and alphabet
def cipher(alpha: str, change: int, alphabet: str) -> str:
    return alphabet[(alphabet.find(alpha) + change) % len(alphabet)]


# The basic mechanism of the Caesar cipher
def caesar() -> str:
    text = clean_text(input('Enter the text ')).upper()
    print('To decrypt, enter the key with a minus sign')
    key = int(input('Enter the key '))
    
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


# The basic mechanism of the Vigenere cipher
def vigenere() -> str:
    text = clean_text(input('Enter the text ')).upper()
    key = clean_text(input('Enter the key ')).upper()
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



#Main program
print("""
        Welcome to the program for encryption using the Vigenere cipher and/or the Caesar cipher.
      """)

while True:
    dialog = input("""
                Main menu:
                1 - Vigenere cipher
                2 - Caesar cipher
                3 - Exit
                """)
    
    if dialog == "1":
        print(vigenere())
    elif dialog == "2":
        print(caesar())
    elif dialog == "3":
        print("\nSee you later!\n")
        break
    else:
        print("Incorrect input, please try again.")
