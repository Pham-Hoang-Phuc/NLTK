import nltk
from nltk.stem import WordNetLemmatizer
from nltk.stem import PorterStemmer

# Khởi tạo
lemmatizer = WordNetLemmatizer()
stemmer = PorterStemmer()

words = ["running", "flies", "better", "leaves"]

print(f"{'Từ gốc':<10} | {'Stemming':<10} | {'Lemmatization':<15}")
print("-" * 40)

for w in words:
    s = stemmer.stem(w)
    l = lemmatizer.lemmatize(w, pos="v") # pos="v" báo cho máy đây là động từ
    print(f"{w:<10} | {s:<10} | {l:<15}")

# Một ví dụ đặc biệt với tính từ
print(f"\nBetter (adj) -> Lemma: {lemmatizer.lemmatize('better', pos='a')}")