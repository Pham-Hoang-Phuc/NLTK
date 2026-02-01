from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import nltk

reviews = [
    "The camera quality is amazing and the pictures are very sharp!",
    "Battery life is disappointing, it dies so quickly.",
    "I love the sleek design and the lightweight body of this laptop.",
    "The screen is blurry and it hurts my eyes while reading."
]

# Ghép các câu thành 1 câu duy nhất
new = " ".join(reviews)

# tách từ
tokens = word_tokenize(new)

# bỏ đi các từ thường gặp và dấu câu
stop_words = stopwords.words("english")
filtered_tokens = [w for w in tokens if w not in stop_words and w.isalnum()]

# định danh các từ loại của từ
pos_tag = nltk.pos_tag(tokens)

# lọc ra những từ là danh từ (NN) và động từ (VB)
nn_count = [w for w in pos_tag if w[1].startswith("NN")]
vb_count = [w for w in pos_tag if w[1].startswith("VB")]
print(nn_count)
print(vb_count)
print()

# dưa từ về từ gốc
ps = PorterStemmer()
stemed_words = [ps.stem(w) for w in filtered_tokens]
print(stemed_words)














