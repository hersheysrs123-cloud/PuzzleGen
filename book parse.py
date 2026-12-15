import random

with open("tom sawyer.txt", "r", encoding="utf-8") as f:
    text = f.read()
print(len(text))
start = text.find("*** START OF THE PROJECT GUTENBERG EBOOK THE ADVENTURES OF TOM SAWYER, COMPLETE ***")
end = text.find("*** END OF THE PROJECT GUTENBERG EBOOK THE ADVENTURES OF TOM SAWYER, COMPLETE ***")
text = text[start:end]
print(len(text))
text = text.replace("\n", " ")
sentences = text.split(". ")
print(len(sentences))
final = []
for sentence in sentences:
    senlen = len(sentence.split())
    if not any(quote in sentence for quote in '"“”') and 8 <= senlen <= 25 :
        if not any(word.isupper() for word in sentence.split() if len(word) > 1):
            final.append(sentence.strip())
with open("quotes.txt", "w", encoding="utf-8") as f:
    for s in final:
        s = s + ".\n"
        f.write(s)
print(random.sample(final, 5))