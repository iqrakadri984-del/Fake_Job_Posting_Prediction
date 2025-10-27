import streamlit as st
import joblib

model=joblib.load("fake_job_model\.pkl")
vectorizer=joblib("tfidf_vectorizer.pkl")

st.title("Fake Job Post Detection App")
st.write("Enter a job description to check if  it's real or fake:")

user_input=st.text_area("Job Description")

if st.button("Predict"):
    if user_input.strip():
        data=vectorizer.transform([user_input])
        prediction=model.predict(data)[0]
        pro=model.predict_proba(data)[0][1]


        if prediction==1:
            st.error(f"Fake Job Posting!(Confidence:{prob*100:.2f}%)")
            else:
                st.success(f"Real Job Posting!(Confidence:{(1-prob)*100:.2f}%)")
                else:
                    st.wraning("Please enter a job description.")
                    
