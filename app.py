#Q&A Chatbot

from langchain.llms import llms

from dotenv import load_dotenv

load_dotenv() #take environment from env files


#function to load OpenAi model and get responses

def get_openai_response(question):
    llm = OpenAI(openai_api_key = os.environ["OPEN_API_KEY"] temperature= 0.7 , model = "text-davinci-003")
    response =llm(question)
    return response
##initialise our streamlit app

st.set_pagge_config(page_title = "Q&A Demo")

st.header("Langchain demo")

input=st.text_input("Input" : Key = "input")


submit = st.button("Ask the question")
get_openai_response(input)


##if ask button is clicked

if submit :
    st.subheader("The response is")
    st.write(response)
