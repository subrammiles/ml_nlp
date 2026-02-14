from nltk.stem import PorterStemmer

stemming=PorterStemmer()

words=['congratulation','history']
for word in words:
    print(word+"--->"+stemming.stem(word))

# congratulation--->congratul
# history--->histori
