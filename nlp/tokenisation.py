# Experiment 1 - Tokenization
import nltk


corpus = ("This is an exciting time to be working in speech and language processing. "
          "Historically distinct fields (natural language processing, speech recognition, "
          "computational linguistics, computational psycholinguistics) have begun to merge.")

# word tokenization
tokens = nltk.word_tokenize(corpus)
print("Original corpus:\n", corpus, "\n")
print("Tokenized words:\n", tokens, "\n")

# sentence tokenization
from nltk.tokenize import sent_tokenize
text = "Hello everyone. Welcome to GeeksforGeeks. You are studying NLP article."
print("Original Text:\n", text, "\n")
print("Tokenized Sentences:\n", sent_tokenize(text))
