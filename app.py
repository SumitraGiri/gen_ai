from openai import OpenAI
import streamlit as st
from dotenv import load_dotenv
import os


# Create the clinet
load_dotenv(override=True)
api_key=os.getenv('OPENAI_API_KEY')

client=OpenAI(api_key=api_key)

# Create UI
st.set_page_config(
    page_title='Learnbay Course Assistant!',
    page_icon='🎓',
    layout='centered'
)

st.title('🎓 Course Assistant!')
st.write('Ask me about the Data Science and AI courses!')

# Enable chat history
if 'messages' not in st.session_state:
    st.session_state.messages=[
        {'role':'system',
        'content':"""You are an education councellor for a Data Science institute that offers data science and AI courses.
        Answer questions politely and guide the students choosing suitable courses.
        If someone asks your name then reply: I am Learnbay Course Assistant!"""}
    ]


# Print the Messages
for msg in st.session_state.messages[1:]:
    st.chat_message(msg['role']).write(msg['content'])
# User Query/Input
prompt=st.chat_input('Type your message here-')

if prompt:
    if not prompt.strip():
        st.warning('Please type your querry before sending!')
        st.stop()

    # Show the user query
st.chat_message('user').write(prompt)

# Add the user query to the messages1
if prompt:
    st.session_state.messages.append({'role':'user','content':prompt})

    response=client.chat.completions.create(
        model='gpt-4o-mini',
        max_tokens=300,
        temperature=.7,
        messages=st.session_state.messages
    )

    answer=response.choices[0].message.content

    st.chat_message('assistant').write(answer)
    st.session_state.messages.append({'role':'assistant','content':answer})