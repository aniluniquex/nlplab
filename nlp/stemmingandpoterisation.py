import nltk
from nltk.stem.porter import PorterStemmer

corpus = ("This is an exciting time to be working in speech and language processing. "
          "Historically distinct fields (natural language processing, speech recognition, "
          "computational linguistics, computational psycholinguistics) have begun to merge.")

tokens = nltk.word_tokenize(corpus)
print("tokenized words:",tokens)

porter = PorterStemmer()
stemwords = [porter.stem(t) for t in tokens]
print("stemmed words:",stemwords)

#lemmatization
import nltk
nltk.download('wordnet')

from nltk.stem import WordNetLemmatizer

corpus2 = "studying studies cries cry"
tokens1 = nltk.word_tokenize(corpus2)
lemmatizer = WordNetLemmatizer()
lem_words = [lemmatizer.lemmatize(t) for t in tokens1]
print("original:",corpus2)
print("tokenised words:",tokens1)
print("lemmatised words",lem_words)
