import streamlit as st
from rag import process_documents, rag_chain

st.title("Document Q/A Tool")

st.sidebar.header("Upload Document")
uploaded_file = st.sidebar.file_uploader("Choose a document file", type=["pdf", "docx", "txt", "md"])
process_button = st.sidebar.button("Process Document")
placeholder = st.empty()

if uploaded_file is not None:
    with open(f"temp_{uploaded_file.name}", "wb") as f:
        f.write(uploaded_file.getbuffer())
    placeholder.info("Uploading Document...")
else:
    placeholder.info("Please upload a document file to proceed.")
    
if process_button and uploaded_file is not None:
    for status in process_documents(f"temp_{uploaded_file.name}"):
        placeholder.info(status)

elif uploaded_file:
    placeholder.error("Click 'Process Document' to start processing the uploaded file.")
else:
    placeholder.error("Please upload a document file to proceed.")


query = st.chat_input("Write your question here...")

if 'messages' not in st.session_state:
    st.session_state['messages'] = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if query:
    with st.chat_message("user"):
        st.markdown(query)  
    st.session_state.messages.append({"role": "user", "content": query})
    with placeholder.info("Thinking..."):     
        response = rag_chain(query)
    with st.chat_message("assistant"):
        placeholder.info("Hope this helps!")
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
    