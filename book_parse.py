import random

with open("bacon.txt", "r", encoding="utf-8") as f:
    text = f.read()
print(len(text))
start = text.find("*** START OF THE PROJECT GUTENBERG EBOOK THE ESSAYS OR COUNSELS, CIVIL AND MORAL ***")
end = text.find("*** END OF THE PROJECT GUTENBERG EBOOK THE ESSAYS OR COUNSELS, CIVIL AND MORAL ***")
text = text[start:end]
print(len(text))
text = text.replace("\n", " ")
sentences = text.split(". ")
print(len(sentences))
final = []
banned = ('he', 'she', 'his', 'her', 'hers', 'him', 'they', 'them', 'their', 'et', 'est', 'non', 'qui', 'quod', 'quae', 'sed', 'nec', 'ut')
for sentence in sentences:
    senlen = len(sentence.split())
    if not any(quote in sentence for quote in '"“”') and 8 <= senlen <= 30 :
        if not any(word.isupper() for word in sentence.split() if len(word) > 1):
            words = [w.strip(".,;:!?-—_") for w in sentence.lower().split()]
            if not any(w in words for w in banned):
                if not sentence.startswith(("But ", "And ", "For ", "Yet ")):
                    final.append(sentence.strip())
with open("quotes.txt", "w", encoding="utf-8") as f:
    for s in final:
        s = s + ".\n"
        f.write(s)
print(random.sample(final, 10))