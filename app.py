import streamlit as st
import pandas as pd

# Read CSV file
data = pd.read_csv("responses.csv")

# Title
st.title("🎓 College AI Chatbot")

# Show available questions
st.subheader("📋 Available Questions")

for q in data["question"]:
    st.write("•", q)

st.divider()

# Dropdown option
st.subheader("📌 Select a Question")

selected_question = st.selectbox(
    "Choose a question",
    data["question"]
)

if st.button("Get Answer"):

    answer = data.loc[
        data["question"] == selected_question,
        "answer"
    ].values[0]

    st.success(answer)

st.divider()

# Chatbot section
st.subheader("💬 Ask Your Own Question")

question = st.text_input("Type your question here:")

if question:

    found = False

    for index, row in data.iterrows():

        if row["question"] in question.lower():

            st.success(row["answer"])
            found = True
            break

    if not found:
        st.warning("Sorry, I don't know the answer.")