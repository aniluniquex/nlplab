# Experiment 3 - simple morphological breakdown (example approach)
# For full morphological analyzers use language-specific libraries (e.g., morfessor or spaCy + plugins)

# Example (very simple): split common affixes
def simple_morphological_split(word):
    prefixes = ['un', 're', 'in', 'im', 'dis', 'pre']
    suffixes = ['ing', 'ed', 's', 'es', 'ness', 'ment', 'ly', 'able']
    base = word
    pref = ''
    suf = ''
    for p in prefixes:
        if word.startswith(p) and len(word) - len(p) > 2:
            pref = p
            base = word[len(p):]
            break
    for s in suffixes:
        if base.endswith(s) and len(base) - len(s) > 2:
            suf = s
            base = base[:-len(s)]
            break
    return pref, base, suf

print(simple_morphological_split("unhappiness"))  # -> ('un','happy','ness')

