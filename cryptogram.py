import random
import string

def cryptogram(quotes):
    author = "Francis Bacon"
    crypt = random.choice(quotes).upper()
    alphabets = string.ascii_uppercase
    shuffled = list(alphabets)
    phrase = []
    while True:
        random.shuffle(shuffled)
        matches = [x == y for x, y in zip(alphabets, shuffled)]
        if not any(matches):
            final_alpha = dict(zip(alphabets, shuffled))
            break
    for ch in crypt:
        if ch in final_alpha:
            phrase.append(final_alpha[ch])
        else:
            phrase.append(ch)
    final = "".join(phrase)
    return final, author