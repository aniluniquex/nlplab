# Experiment 6 - NER using spaCy
import spacy
# Install model once (command line): python -m spacy download en_core_web_sm
nlp = spacy.load("en_core_web_sm")

content = ("Trinamool Congress leader Mahua Moitra has moved the Supreme Court "
           "against her expulsion from the Lok Sabha over the cash-for-query allegations against her. "
           "Moitra was ousted from the Parliament last week after the Ethics Committee "
           "of the Lok Sabha found her guilty of jeopardising national security by sharing her "
           "parliamentary portals login credentials with businessman Darshan Hiranandani.")

doc = nlp(content)
for ent in doc.ents:
    print(ent.text, ent.start_char, ent.end_char, ent.label_)

# Optional: display in Jupyter or supported frontend
from spacy import displacy
# displacy.render(doc, style='ent')   # uncomment when running in an environment that supports rendering
