##Coversational Q&A Chatbot

import streamlit as st
from langchain.schema import HumanMessage, SystemMessage , AIMessage
from langchain.chat_models import ChatOpenAI



##streamlit UI

st.set+page_config(page_title = "Conversational Q&A chatbot")
st.header ("Hey , Lets Chat")

from dotenv import load_dotenv
load_dotenv()

import os

chat = ChatOpenAI(temperature = 0.5)

if 'flowmessages' not in st.session_state:
    st.session_state['flowmessages']=[
        SystemMessage(content = "You are comedian AI assistant")
    ]

##Function to load OpemAI model and get responses:

def get_chatmodel_response(question):

    st.session_state['flowmessages']. append(HumanMessage(content = question))
    answer = chat(st.session_state['flowmessages'])
    st.session_state['flowmessages']. append(AIMessage(content = answer.content))
    #llm = OpenAI(model name = "text-davinci-003" , temperature = 0.5)
    #response = llm(question)
    return answer.content


input = st.text_input("Input:" , key = "input")
response = get_chatmodel_response(input)



