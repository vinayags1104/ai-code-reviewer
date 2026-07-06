import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

def review_code(code, language):
    # mock review - replace with Claude API when credits available
    return {
        "score": 7,
        "language": language,
        "bugs": [
            "No error handling - what if input is None?",
            "Variable names are not descriptive enough"
        ],
        "strengths": [
            "Logic is correct",
            "Code is readable",
            "Good use of functions"
        ],
        "improvements": [
            "Add try/except for error handling",
            "Add docstrings to explain what the function does",
            "Use more descriptive variable names"
        ],
        "best_practices": [
            "Add type hints: def function(x: int) -> int",
            "Write unit tests for each function"
        ]
    }

# streamlit UI
st.title("AI Code Review Assistant")
st.write("Paste your code and get instant AI feedback!")

language = st.selectbox(
    "Select language",
    ["Python", "JavaScript", "SQL", "Java"]
)

code = st.text_area(
    "Paste your code here",
    height=300,
    placeholder="def my_function():\n    pass"
)

if st.button("Review My Code"):
    if code:
        with st.spinner("Reviewing your code..."):
            review = review_code(code, language)

            # score
            score = review["score"]
            color = "green" if score >= 7 else "orange" if score >= 5 else "red"
            st.markdown(f"## Code Score: :{color}[{score}/10]")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### 🐛 Bugs Found")
                for bug in review["bugs"]:
                    st.error(bug)

                st.markdown("### ✅ Strengths")
                for strength in review["strengths"]:
                    st.success(strength)

            with col2:
                st.markdown("### 💡 Improvements")
                for imp in review["improvements"]:
                    st.warning(imp)

                st.markdown("### 📚 Best Practices")
                for bp in review["best_practices"]:
                    st.info(bp)
    else:
        st.warning("Please paste some code first!")