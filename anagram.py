import random

def anagram(chosen):
    anagram_choice = chosen.upper()
    phrase = []
    for part in anagram_choice.split():
        word = []
        if part.isalpha():
            word = list(part)
            og_word = list(word)
            if len(word) > 4:
                while True:
                    random.shuffle(word)
                    matches = [x == y for x, y in zip(og_word, word)]
                    if not any(matches):
                        break
            else:
                while True:
                    random.shuffle(word)
                    if word != og_word:
                        break
            final = "".join(word)
            phrase.append(final)
    final_phrase = " ".join(phrase)
    return final_phrase, chosen