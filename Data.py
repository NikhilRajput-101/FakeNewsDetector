# import pandas as pd
# import numpy as np
#
# df1 = pd.read_csv('Fake.csv')
# df1['Target'] = 1
#
# df2 = pd.read_csv('True.csv')
# df2['Target'] = 0
#
# df=pd.concat([df1,df2]).reset_index(drop=True)
#
# data=df[['text','Target']]
#
#
# """
# Lowercase
#
# Remove URLs
#
# Remove punctuation
#
# Tokenization
#
# Stopword removal
#
# Lemmatization (recommended)
# """
#
# #droping some of the columns
#
# data.to_csv("fake_news_combined.csv", index=False)

# import pandas as pd
# import re
# import nltk
# nltk.download('wordnet')
# from nltk.corpus import stopwords
# from nltk.stem import WordNetLemmatizer
#
# df = pd.read_csv("fake_news_combined.csv")
#
# # Remove blank rows
# blanks = df[df['text'].apply(lambda x: isinstance(x, str) and x.isspace())].index
# df.drop(blanks, inplace=True)
#
# lemma = WordNetLemmatizer()
# Stopwords = set(stopwords.words('english'))
#
# def cleantext(text):
#     text = text.lower()
#
#     text = re.sub(r"i'm","i am",text)
#     text = re.sub(r"he's","he is",text)
#     text = re.sub(r"she's","she is",text)
#     text = re.sub(r"it's","it is",text)
#     text = re.sub(r"won't","will not",text)
#     text = re.sub(r"can't","cannot",text)
#
#     text = re.sub(r'[^a-zA-Z0-9]+',' ',text)
#     text = re.sub(r'\s+',' ',text).strip()
#
#     words = [
#         lemma.lemmatize(word)
#         for word in text.split()
#         if word not in Stopwords
#     ]
#
#     return " ".join(words)
#
# df['text'] = df['text'].apply(cleantext)
# df.to_csv("fake_news_combined11.csv", index=False)

#
# from wordcloud import WordCloud
# import matplotlib.pyplot as plt
# import pandas as pd
# import numpy as np

# df=pd.read_csv('fake_news_combined11.csv')
#
# plt.figure(figsize=(20,20))
# wc=WordCloud(max_words = 500 ,width = 1600, height=800).generate(" ".join(df[df.Target==0].text))
# # plt.axis('off')
# plt.imshow(wc,interpolation='bilinear')
# plt.show()

import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Make sure you have downloaded these NLTK resources
# nltk.download('stopwords')
# nltk.download('wordnet')

lemma = WordNetLemmatizer()
Stopwords = set(stopwords.words('english'))

def cleantext(text):
    if not isinstance(text, str):
        return ""  # handle non-string input

    # Convert to lowercase
    text = text.lower()

    # Expand common contractions
    text = re.sub(r"i'm", "i am", text)
    text = re.sub(r"he's", "he is", text)
    text = re.sub(r"she's", "she is", text)
    text = re.sub(r"it's", "it is", text)
    text = re.sub(r"won't", "will not", text)
    text = re.sub(r"can't", "cannot", text)

    # Remove special characters & extra spaces
    text = re.sub(r'[^a-zA-Z0-9]+', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()

    # Remove stopwords and lemmatize
    words = [
        lemma.lemmatize(word)
        for word in text.split()
        if word not in Stopwords
    ]

    return " ".join(words)








