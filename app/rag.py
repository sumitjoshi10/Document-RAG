from dotenv import load_dotenv
from pathlib import Path
import os


from langchain_groq import ChatGroq
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader, PDFPlumberLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

### Constants
LLM_MODEL = os.getenv("GROQ_MODEL")
CHUNK_SIZE = 1000
TEMPERATURE = 0.9
MAX_TOKENS = 1024
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
# VECTORSTORE_DIR = Path(__file__).parent / "resources/vectorstore"
COLLECTION_NAME = "documents"

### Global Variables
llm = None
vector_store = None

def initialize_components() -> None:
    '''
    This function initializes the necessary components like Vector DB, LLM, etc.
    : param: None
    : return: None
    '''
    global llm, vector_store
    if llm is None:
        llm = ChatGroq(
            model=LLM_MODEL,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS
        )
        
    if vector_store is None:
        ef = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL
        )
        
        vector_store = Chroma(
            collection_name=COLLECTION_NAME,
            embedding_function=ef,
            # persist_directory=str(VECTORSTORE_DIR)
        )

def process_documents(documents_path : str):
    ''''
    This function scraps the content from the document path provided and store in Vector DB.
    : param documents_path: Path to the document to be processed
    : return: None
    '''
    yield "Initializing Components"
    initialize_components()

    yield "Resetting Vector Store"
    vector_store.reset_collection()
    
    
    ### Reading the extention of the document
    doc_path = Path(documents_path)
    suffix = doc_path.suffix.lower()
    
    if suffix == ".pdf":
        yield "Loading Data from PDF"
        loader = PyPDFLoader(str(doc_path))
        # loader = PDFPlumberLoader(str(doc_path))
    
    elif suffix == ".docx":
        yield "Loading Data from DOCX"
        loader = Docx2txtLoader(str(doc_path))
        
    elif suffix == ".txt" or suffix == ".md":
        yield "Loading Data from Text/Markdown"
        loader = TextLoader(str(doc_path), encoding="utf8")
    else:
        raise ValueError("Unsupported file format. Please provide a PDF, DOCX, TXT, or MD file.")
    
    data = loader.load()


    yield "Splitting Data into Chunks"
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ".", " "],
        chunk_size=CHUNK_SIZE,
    )
    
    docs = text_splitter.split_documents(data)

    yield "Adding chunks to Vector Store"
    vector_store.add_documents(docs)
    
    yield "Done adding docs to vector database...✅ you can query now!"

def get_relevant_qa(query):
    '''
    With a given query, fetch the top k relevant documents from the vector store.   
    
    : param query: The input query string asked by the user
    : return: List of relevant documents with their similarity scores
    '''
    if not vector_store:
        raise RuntimeError("Vector database is not initialized ")
    
    return vector_store.similarity_search_with_score(query, k=3)

def generate_answer(query, context):
    '''
    Generate answer from LLM based on the provided context.
    
    : param query: The input query string asked by the user
    : param context: The context string retrieved from the vector store
    : return: Generated answer from LLM
    '''
    
    ## Define the prompt template
    prompt = ChatPromptTemplate([
            ("system", '''
                Given the following context and question, generate answer based on this context only.
                If the answer is not found in the context, kindly state "I don't know". Don't try to make up an answer.
    
                CONTEXT: {context}
            '''),
            ("user", "Answer this question: {query}")
        ])
    
    
    ## Create the LLM Chain
    chain = prompt | llm
    
    
    ## Invoke the chain to get the answer
    answer =  chain.invoke({
        "context": context,
        "query": query
    })
    
    ## Return the answer
    return answer

def rag_chain(query):
    '''
    End to End RAG pipeline to generate answer from query.
    
    : param query: The input query string asked by the user
    : return: Generated answer from LLM
    '''
    # 1. Retrieve top-k relevant FAQ documents
    result = get_relevant_qa(query)
    
     # 2. Build context from retrieved answers
    context = " ".join([doc.page_content for doc, score in result])
    print("Context:", context)
    
    # 3. Generate the Answer
    answer = generate_answer(query, context)
    return answer.content

    

if __name__ == "__main__":
    document_path = Path(__file__).parent  /"resources/sample.docx"
    process_documents(document_path)
    # query = "Whoes Resume is this?"
    # query = "Whoes Resume is this and What are the key skills mentioned in the resume?"
    query = "What is this document about?"
    answer = rag_chain(query)
    print(answer)