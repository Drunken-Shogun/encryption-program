#
# Declaration of constants used in the code
from string import ascii_lowercase, ascii_uppercase

RUS_LOW = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
RUS_UP = RUS_LOW.upper()


# A function that performs an offset for a character. The character and the offset index are supplied.
def caesar_cipher(alpha: str, change: int) -> str:
    if alpha.isupper():
        return ascii_uppercase[(ascii_uppercase.find(alpha) + change) % 26]
    else:
        return ascii_lowercase[(ascii_lowercase.find(alpha) + change) % 26]


phrase, step = input(), 1
phrase_new = ''

words = phrase.split()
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
    phrase_new += [word_new]


#for char in phrase:
    #if char.isalpha():
        #phrase_new += caesar_cipher(char, step)
    #else:
        #phrase_new += char

print(*phrase_new)