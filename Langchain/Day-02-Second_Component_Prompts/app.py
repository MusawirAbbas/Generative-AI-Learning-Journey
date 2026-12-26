
# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# import streamlit as st
# from langchain_core.prompts import load_prompt

# # Load environment variables
# load_dotenv()

# # Initialize Groq model
# model = ChatGroq(
#     model="llama-3.3-70b-versatile"
# )

# # Application heading
# st.header("Research Tool")

# # Select research paper
# paper_input = st.selectbox(
#     "Select Research Paper Name",
#     [
#         "Attention Is All You Need",
#         "BERT: Pre-training of Deep Bidirectional Transformers",
#         "GPT-3: Language Models are Few-Shot Learners",
#         "Diffusion Models Beat GANs on Image Synthesis"
#     ]
# )

# # Select explanation style
# style_input = st.selectbox(
#     "Select Explanation Style",
#     [
#         "Beginner-Friendly",
#         "Technical",
#         "Code-Oriented",
#         "Mathematical"
#     ]
# )

# # Select explanation length
# length_input = st.selectbox(
#     "Select Explanation Length",
#     [
#         "Short (1-2 paragraphs)",
#         "Medium (3-5 paragraphs)",
#         "Long (detailed explanation)"
#     ]
# )

# # Load saved prompt template
# template = load_prompt("template.json")

# # Summarize button
# if st.button("Summarize"):

#     # Connect prompt template with Groq model
#     chain = template | model

#     # Execute the chain
#     result = chain.invoke({
#         "paper_input": paper_input,
#         "style_input": style_input,
#         "length_input": length_input
#     })

#     # Display AI response
#     st.write(result.content)




import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import load_prompt

# Display application heading
st.set_page_config(page_title="Research Tool")
st.title("Research Paper Summarizer")

st.write("Welcome to the Research Tool!")

# Load environment variables
load_dotenv()

# User inputs
paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis"
    ]
)

style_input = st.selectbox(
    "Select Explanation Style",
    ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"]
)

length_input = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)"
    ]
)

# Summarize button
if st.button("Summarize"):

    try:
        # Check API key
        if not os.getenv("GROQ_API_KEY"):
            st.error("GROQ_API_KEY is missing from your .env file.")

        else:
            with st.spinner("Generating your summary..."):

                # Initialize Groq model
                model = ChatGroq(
                    model="openai/gpt-oss-120b"
                )

                # Load prompt template
                template = load_prompt("template.json")

                # Create LangChain
                chain = template | model

                # Generate response
                result = chain.invoke({
                    "paper_input": paper_input,
                    "style_input": style_input,
                    "length_input": length_input
                })

                # Display AI response
                st.subheader("Research Paper Summary")
                st.write(result.content)

    except Exception as e:
        st.error(f"Something went wrong: {e}")
