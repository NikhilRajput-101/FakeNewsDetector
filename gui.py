import streamlit as st
import joblib
import Data

# Load trained model
model = joblib.load("fake_news_model.pkl")

# Page title
st.set_page_config(page_title="Fake News Detector", layout="centered")

st.title("📰 Fake News Detection App")
st.write("Enter a news article to check whether it is **Fake** or **Real**.")

# Text input
input = st.text_area("Enter News Text", height=200)
user_input=Data.cleantext(input)


# Predict button
if st.button("Check News"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        prediction = model.predict([user_input])[0]

        if prediction == 1:
            st.error("❌ This news is **FAKE**")
        else:
            st.success("✅ This news is **REAL**")


#"C:\Users\ASUS\Pictures\Desktop\Fake News detector"
