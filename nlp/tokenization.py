from nltk.tokenize import sent_tokenize
from nltk.tokenize import word_tokenize
corpus='Hi This is Subram Miles,I am a Movie maker'

documents=sent_tokenize(corpus)
print(documents)

for sentences in documents:
    print(sentences)

# Paragrapg or sentences to word

words=word_tokenize(corpus)

print(words)