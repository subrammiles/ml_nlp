from nltk.stem import WordNetLemmatizer

lemmatizer=WordNetLemmatizer()
test1=lemmatizer.lemmatize("going")
print(test1)
test2=lemmatizer.lemmatize("congratulation")
print(test2)
test3=lemmatizer.lemmatize("history")
print(test3)

# going
# congratulation
# history