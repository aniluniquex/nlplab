# Experiment 8 - WordNet relationships
import nltk
nltk.download('wordnet')
nltk.download('omw-1.4')
from nltk.corpus import wordnet

word_to_check = "dog"
synonyms = set()
antonyms = set()
hypernyms = set()
hyponyms = set()

for syn in wordnet.synsets(word_to_check):
    for lemma in syn.lemmas():
        synonyms.add(lemma.name())
        if lemma.antonyms():
            antonyms.add(lemma.antonyms()[0].name())
    for hyper in syn.hypernyms():
        hypernyms.update([l.name() for l in hyper.lemmas()])
    for hypo in syn.hyponyms():
        hyponyms.update([l.name() for l in hypo.lemmas()])

print("Word:", word_to_check)
print("Synonyms:", list(synonyms))
print("Antonyms:", list(antonyms))
print("Hypernyms:", list(hypernyms))
print("Hyponyms:", list(hyponyms))

# function version
def get_wordnet_relationships(word):
    synonyms = set()
    antonyms = set()
    hypernyms = set()
    hyponyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
            if lemma.antonyms():
                antonyms.add(lemma.antonyms()[0].name())
        for hyper in syn.hypernyms():
            hypernyms.update([l.name() for l in hyper.lemmas()])
        for hypo in syn.hyponyms():
            hyponyms.update([l.name() for l in hypo.lemmas()])
    return {
        "word": word,
        "synonyms": list(synonyms),
        "antonyms": list(antonyms),
        "hypernyms": list(hypernyms),
        "hyponyms": list(hyponyms)
    }

print(get_wordnet_relationships("cat"))
