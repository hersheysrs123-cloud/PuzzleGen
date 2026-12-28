import random
import string

def cryptogram(crypt):
    """Cryptogram Creation Function"""
    # Capitalise, Declare author, variables and lists
    crypt = crypt.upper()
    author = "La Rochefoucauld"
    alphabets = string.ascii_uppercase
    shuffled = list(alphabets)
    phrase = []
    # Shuffle key while making sure no letter is in its oiginal position
    while True:
        random.shuffle(shuffled)
        matches = [x == y for x, y in zip(alphabets, shuffled)]
        if not any(matches):
            final_alpha = dict(zip(alphabets, shuffled))
            break
    # Create cryptogram character list
    for ch in crypt:
        if ch in final_alpha:
            phrase.append(final_alpha[ch])
        else:
            phrase.append(ch)
    # Join the list to a string anc return values
    final = "".join(phrase)
    return final, author, crypt