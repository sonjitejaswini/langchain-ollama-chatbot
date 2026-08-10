from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st


# Prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful assistant. Please respond to the user queries in a concise and informative manner."
    ),
    (
        "human",
        "Question: {question}"
    )
])


# Streamlit UI
st.title("LangChain Chatbot with Ollama")

input_text = st.text_input("Enter your question:")


# LLM
llm = ChatOllama(
    model="llama2"
)

# Output parser
output_parser = StrOutputParser()

# Chain
chain = prompt | llm | output_parser


# Get response
if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)