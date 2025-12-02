# Experiment 10 - Word generator examples
import nltk
from nltk.corpus import words
import random

nltk.download('words')
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

# Example 1: Generate a random word starting with a letter
def generate_word_by_starting_letter(starting_letter):
    word_list = [w for w in words.words() if w.startswith(starting_letter)]
    return random.choice(word_list) if word_list else None

print("Generated word (starting with 's'):", generate_word_by_starting_letter('s'))

# Example 2: Generate a word of specific POS (approximate - uses POS tagger over full wordlist)
def generate_word_by_part_of_speech(pos_tag_prefix):
    # pos_tag_prefix example 'N' for nouns, 'V' for verbs, 'J' for adjectives
    # WARNING: pos tagging all words is slow. Use a sample or curated list in practice.
    sample = random.sample(words.words(), 5000)  # sample to speed up
    tagged = nltk.pos_tag(sample)
    candidates = [w for w, t in tagged if t.startswith(pos_tag_prefix)]
    return random.choice(candidates) if candidates else None

print("Generated word (noun-ish):", generate_word_by_part_of_speech('N'))

# Example 3: Generate words with specific length and starting letter
def generate_word_by_length_and_starting_letter(length, starting_letter):
    word_list = [w for w in words.words() if len(w) == length and w.startswith(starting_letter)]
    return random.choice(word_list) if word_list else None

print("Generated word (length=6, starts with 'p'):", generate_word_by_length_and_starting_letter(6, 'p'))
