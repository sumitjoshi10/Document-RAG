import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.title("Document Q/A Tool")

st.sidebar.header("Upload Document")
uploaded_file = st.sidebar.file_uploader("Choose a document file", type=["pdf", "docx", "txt", "md"])
process_button = st.sidebar.button("Process Document")

placeholder = st.empty()

    
if process_button and uploaded_file:
    placeholder.info("Uploading document...")
    
    response = requests.post(
        f"{API_URL}/upload",
        files={"file": uploaded_file},
        stream=True
    )
    
    for line in response.iter_lines():
        if line:
            placeholder.info(line.decode())
    if response.status_code == 200:
        placeholder.success("Done adding docs to vector database...✅ you can query now!")
    else:
        placeholder.error("❌ Processing failed")

elif uploaded_file:
    placeholder.info("Click 'Process Document' to start processing.")
else:
    placeholder.info("Please upload a document file.")

query = st.chat_input("Ask a question about the document")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with placeholder.info("Thinking..."):
        res = requests.post(
            f"{API_URL}/query",
            json={"query": query}
        )

    answer = res.json()["answer"]

    with st.chat_message("assistant"):
        placeholder.info("Hope this helps!")
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

    