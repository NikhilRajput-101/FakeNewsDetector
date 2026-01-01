import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

df=pd.read_csv("fake_news_combined11.csv")
df = df.dropna(subset=['text'])
x=df["text"]
y=df["Target"]

X_train,X_test,y_train,y_test=train_test_split(x,y,test_size=0.33,random_state=42)
vectorizer=TfidfVectorizer()
# X_train_tfidf=vectorizer.fit_transform(X_test)


from sklearn.svm import LinearSVC
# clf=LinearSVC()
# clf.fit(X_train_tfidf,y_train)
from sklearn.pipeline import Pipeline
text_clf=Pipeline([('vectorizer', TfidfVectorizer()),('clf', LinearSVC())])
text_clf.fit(X_train,y_train)

prediction =text_clf.predict(X_test)

from sklearn import metrics
print(metrics.classification_report(y_test,prediction))
print(metrics.accuracy_score(y_test,prediction))

import joblib
joblib.dump(text_clf, "fake_news_model.pkl")
print("Model saved")



