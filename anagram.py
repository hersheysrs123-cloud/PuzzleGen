import random

def anagram(chosen):
    """Anagram Creation Function"""
    # Capitalise, and Declare list
    anagram_choice = chosen.upper()
    phrase = []
    # Shuffle word
    for part in anagram_choice.split():
        word = []
        if part.isalpha():
            word = list(part)
            og_word = list(word)
            if len(word) > 4:
                # Make sure no characters stay in original position
                while True:
                    random.shuffle(word)
                    matches = [x == y for x, y in zip(og_word, word)]
                    if not any(matches):
                        break
            else:
                # Make sure new word is not eqaul to the original word
                while True:
                    random.shuffle(word)
                    if word != og_word:
                        break
            # Obtain final shuffled word
            final = "".join(word)
            phrase.append(final)
    # Obtain final shuffled phrase (if any) and return value
    final_phrase = " ".join(phrase)
    return final_phrase, chosen