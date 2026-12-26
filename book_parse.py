import random
import re

with open("book.txt", "r", encoding="utf-8") as f:
    text = f.read()
print(f"Initial Length: {len(text)}")
start = text.find("""1.--What we term virtue is often but a mass of various actions and
divers interests, which fortune, or our own industry, manage to arrange;
and it is not always from valour or from chastity that men are brave,
and women chaste.""")
end = text.find("THE FIRST SUPPLEMENT")
text = text[start:end]
print(f"Final Length: {len(text)}")
sentences = text.split("\n\n")
print(f"Initial Quotes: {len(sentences)}")
finalmax = []

for sentence in sentences:
    sentence = sentence.strip()
    if re.match(r"\d+\.--", sentence):
        sentence = sentence.replace("\n", " ").strip()
        sentence = re.sub(r"\[.*?\]", "", sentence).strip()
        senlen = len(sentence.split())
        if 5 <= senlen <= 30:
            finalmax.append(sentence.split(".--", 1)[1])
print(f"Final Quotes: {len(finalmax)}")

# for i in range(0, 5):
    # print(finalmax[i])

with open("quotes.txt", "w", encoding="utf-8") as f:
    for s in finalmax:
        s = s + "\n"
        f.write(s)

# print(random.sample(finalmax, 10))