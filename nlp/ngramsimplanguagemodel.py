# Experiment 5 - N-grams (bigrams/trigrams)
import nltk
nltk.download('punkt')
from nltk.util import ngrams
from nltk.tokenize import word_tokenize

sentence = "This is a sentence ."
tokens = word_tokenize(sentence)
bigrams = list(ngrams(tokens, 2))
trigrams = list(ngrams(tokens, 3))
print("Bigrams:", bigrams)
print("Trigrams:", trigrams)

# Optional: build a small MLE trigram model with nltk.lm
from nltk.lm import MLE
from nltk.lm.preprocessing import padded_everygram_pipeline

text = "I love working with natural language processing. I love nlp most."
sentences = [nltk.word_tokenize(s) for s in nltk.sent_tokenize(text)]
n = 3  # use trigrams
train_data, padded_vocab = padded_everygram_pipeline(n, sentences)
model = MLE(n)
model.fit(train_data, padded_vocab)

# generate next words (example)
next_word = model.generate(2, random_seed=42)  # generates 2 tokens
print("Generated (2 tokens):", " ".join(next_word))
