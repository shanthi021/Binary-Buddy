import streamlit as st

st.set_page_config(page_title="AI Learning Buddy")

st.title("🤖 AI Learning Buddy")

topic = st.text_input("Enter Topic")

activity = st.selectbox(
    "Choose Activity",
    [
        "Explain Topic",
        "Real-life Example",
        "Quiz"
    ]
)

if st.button("Generate"):

    if activity == "Explain Topic":
        st.write(f"Explanation of {topic}")
        st.write(
            f"{topic} is an important concept. It helps solve problems efficiently. "
            "Understanding its basic principles makes learning advanced topics easier."
        )

    elif activity == "Real-life Example":
        st.write(f"Real-life Example of {topic}")
        st.write(
            "Think of searching for a word in a dictionary. "
            "Instead of checking every page, you open the middle page first."
        )

    elif activity == "Quiz":
        st.write("Quiz")

        st.write("1. What is Binary Search used for?")
        st.write("Answer: Searching in sorted data")

        st.write("2. What element is checked first?")
        st.write("Answer: Middle element")

        st.write("3. Time Complexity?")
        st.write("Answer: O(log n)")
