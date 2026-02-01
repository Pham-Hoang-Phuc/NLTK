from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords, wordnet
from nltk.stem import WordNetLemmatizer, PorterStemmer
import nltk


reviews = [
    "The camera quality is amazing and the pictures are very sharp!",
    "Battery life is disappointing, it dies so quickly.",
    "I love the sleek design and the lightweight body of this laptop.",
    "The screen is blurry and it hurts my eyes while reading."
]

# Hàm check từng từ và lấy ra dạng danh từ, động từ,... của từ đó
def get_wordnet_pos(word:str):
    tag = nltk.pos_tag([word])[0][1][0].upper()
    tag_dict = {"J": wordnet.ADJ,
                "N": wordnet.NOUN,
                "V": wordnet.VERB,
                "R": wordnet.ADV}
    return tag_dict.get(tag, wordnet.NOUN)

# Ghép tất cả vào thành 1 câu
new_sentances = " ".join(reviews)

# Tách tokens
tokens = word_tokenize(new_sentances.lower())

# Lọc stopwords
stop_words = stopwords.words("english")
filtered_tokens = [w for w in tokens if w not in stop_words and w.isalnum()]

# Stemmer: So sánh giữa PorterStemmer và WordNetLemmatizer
lm = WordNetLemmatizer()
ps = PorterStemmer()

stemmed_words = []
porter = []
for w in filtered_tokens:
    pos_w = get_wordnet_pos(w)
    stemmed_words.append(lm.lemmatize(w, pos=pos_w))
    porter.append(ps.stem(w))

# OUTPUT
print(filtered_tokens)
print()
print(stemmed_words)
print()
print(porter)
