from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import nltk

text = "The players are running fastly in the field. They love playing football in the rain."

tokens = word_tokenize(text.lower())
# print(tokens)

stop_words = set(stopwords.words("english"))
# print(stop_words)

filtered_tokens = [w for w in tokens if w not in stop_words and w.isalnum()]
# print(filtered_tokens)

ps = PorterStemmer()
stemmed_words = [ps.stem(w) for w in filtered_tokens]
# print(stemmed_words)

pos_tags = nltk.pos_tag(filtered_tokens)
print(pos_tags)