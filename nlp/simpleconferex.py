# Experiment 9 - simple rule-based coreference resolution
import nltk
nltk.download('punkt')
nltk.download('stopwords')
from nltk.tokenize import sent_tokenize, word_tokenize

text = "John met Sarah at the park. He gave her a flower. She was happy."
sentences = sent_tokenize(text)
words_per_sentence = [word_tokenize(s) for s in sentences]

pronoun_map = {
    'he': 'John', 'his': 'John', 'him': 'John',
    'she': 'Sarah', 'her': 'Sarah'
}

def resolve_coreferences(sentences_tokenized):
    resolved_sentences = []
    for sent in sentences_tokenized:
        resolved = []
        for word in sent:
            lower = word.lower()
            if lower in pronoun_map:
                resolved.append(pronoun_map[lower])
            else:
                resolved.append(word)
        resolved_sentences.append(resolved)
    return resolved_sentences

resolved = resolve_coreferences(words_per_sentence)
for sent in resolved:
    print(" ".join(sent))
