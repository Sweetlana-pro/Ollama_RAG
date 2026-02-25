## 1. Ingest PDF Files
# 2. Extract Text from PDF Files and split into small chunks
# 3. Send the chunks to the embedding model
# 4. Save the embeddings to a vector database
# 5. Perform similarity search on the vector database to find similar documents
# 6. retrieve the similar documents and present them to the user
## run pip install -r requirements.txt to install the required packages

from langchain_community.document_loaders import UnstructuredPDFLoader
from langchain_community.document_loaders import OnlinePDFLoader
import os

doc_path = "./data/Admission (7).pdf"
model = "llama3.2"

#==== Local pdf file upload ====
if doc_path:
    loader = UnstructuredPDFLoader(doc_path) #file_path=doc_path
    data = loader.load()
    print("Loaded ")#print("done loading")#print(f"Loaded {len(data)} documents from {doc_path}")
else:
    print("Upload a pdf file")
#Preview first page
if data:
    content = data[0].page_content   
    #print(content[:200])  # Print the first 500 characters of the first page
else:
    print("No data loaded from PDF.")

#==== End of PDF ingestion ====


#==== Extract text from PDF files and split into small chunks ====
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma

# Split the text into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=300)
chunks = text_splitter.split_documents(data)
print("Done splitting")
#print(f"Number of chunks: {len(chunks)}")
#print(f"First chunk: {chunks[0].page_content[:200]}...")  # Print the first 500 characters of the first chunk

#==== Add to vector database ====
import ollama
ollama.pull("nomic-embed-text")

vector_db = Chroma.from_documents(documents=chunks, embedding=OllamaEmbeddings(model="nomic-embed-text"), collection_name="simple_rag",)
print("Added to vector database")

# ==== Retrieval ====
from langchain.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama
from langchain_core.runnables import RunnablePassthrough
from langchain.retrievers.multi_query import MultiQueryRetriever

# Set up our model to use for generating responses
llm = ChatOllama(model=model)

# a simple technique to generate multiple queries from a single input question
# based on those questions, getting the best of both worlds.

QUERY_PROMPT = PromptTemplate(input_variables=["question"],
    template="""You are an AI language model assistant. Your task is to generate five
    different versions of the given user question to retrieve relevant documents from
    a vector database. By generating multiple perspectives on the user question, your
    goal is to help the user overcome some of the limitations of the distance-based
    similarity search. Provide these alternative questions separated by newlines.
    Original question: {question}""",)

retriever = MultiQueryRetriever.from_llm(
    vector_db.as_retriever(), llm, prompt=QUERY_PROMPT, )

# RAG prompt
template = """Answer the question based on the context below.
{context}
Question: {question}
"""

prompt = ChatPromptTemplate.from_template(template)

chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

#res = chain.invoke(input=("What is Riptide?",))
#res = chain.invoke(input=("What points should I be aware as a business owner?",))
#res = chain.invoke(input=("What is this document about?",))
res = chain.invoke(input=("What are the admission requirements?",))
#res = chain.invoke(input=("who is a president of USA?",))

print(res)  
