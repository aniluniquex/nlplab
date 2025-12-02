# Experiment 4 - POS Tagging
import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
from nltk.tokenize import word_tokenize

text = ("By unstructured databases, I mean data that is not structured at all. "
        "For example, an excel spreadsheet can be thought of as a structured database "
        "with ordered rows and columns.")
tokenized = word_tokenize(text)
print("Tokenized:\n", tokenized)

postagged = nltk.pos_tag(tokenized)
print("\nPOS tagged (word, tag):\n", postagged)

# Example: print all adjectives (JJ)
print("\nAdjectives in sentence:")
for word, tag in postagged:
    if tag.startswith('JJ'):
        print(word)
