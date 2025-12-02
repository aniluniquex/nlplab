# Experiment 7 - Chunking to extract Noun Phrases (shallow parsing)
import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
from nltk.tokenize import word_tokenize

sentence = "The quick brown fox jumps over the lazy dog."
tokens = word_tokenize(sentence)
pos_tags = nltk.pos_tag(tokens)

# simple NP grammar
grammar = r"NP: {<DT>?<JJ>*<NN.*>+}"
cp = nltk.RegexpParser(grammar)
tree = cp.parse(pos_tags)
print(tree)

# extract noun phrase chunks
for subtree in tree.subtrees():
    if subtree.label() == 'NP':
        np = " ".join(word for word, tag in subtree.leaves())
        print("Noun Phrase:", np)
