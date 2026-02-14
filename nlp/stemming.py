from nltk.stem import PorterStemmer

stemming=PorterStemmer()

words=['eating','eats','eaten','writing','writes']
for word in words:
    print(word+"--->"+stemming.stem(word))


# eating--->eat
# eats--->eat
# eaten--->eaten
# writing--->write
# writes--->write