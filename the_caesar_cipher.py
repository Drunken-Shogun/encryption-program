#
# Declaration of constants used in the code
from string import ascii_lowercase, ascii_uppercase

RUS_LOW = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
RUS_UP = RUS_LOW.upper()


# A function that performs an offset for a character. The character, the offset index are supplied and alphabet
def cipher(alpha: str, change: int, alphabet: str) -> str:
    return alphabet[(alphabet.find(alpha) + change) % len(alphabet)]


# It parses the word character by character and determines which dictionary it belongs to
def one_step_caesar(phrase: str, step: int) -> str:
    phrase_new = ''
    
    for char in phrase:
        if char in ascii_lowercase:
            phrase_new += cipher(char, step, ascii_lowercase)
        elif char in RUS_LOW:
            phrase_new += cipher(char, step, RUS_LOW)
        elif char in ascii_uppercase:
            phrase_new += cipher(char, step, ascii_uppercase)
        elif char in RUS_UP:
            phrase_new += cipher(char, step, RUS_UP)
        else:
            phrase_new += char
    
    return phrase_new


#The function cleans the string of all non-letter characters
def clean_text(phrase: str) -> str:
    return ''.join([letter for letter in phrase if letter.isalpha()])




"""words = phrase.split()
letters_len = []

for word in words:
    letters_len += [len(''.join([letter for letter in word if letter.isalpha()]))]

phrase_new = []

for i in range(len(words)):
    word_new = ''
    for char in words[i]:
        if char.isalpha():
            word_new += caesar_cipher(char, letters_len[i])
        else:
            word_new += char
    phrase_new += [word_new] """

phrase, step = input(), int(input())

print(one_step_caesar(phrase, step))
print(clean_text(phrase))