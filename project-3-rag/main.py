import os
import sys
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# Load environment variables
load_dotenv()

# Verify API key
if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your_openai_api_key_here":
    print("WARNING: Please set your OPENAI_API_KEY in the .env file")
    sys.exit(1)

def setup_rag_pipeline(file_path: str):
    """
    Sets up a simple Retrieval-Augmented Generation (RAG) pipeline.
    """
    print(f"📄 Step 1: Loading document '{file_path}'...")
    loader = TextLoader(file_path)
    docs = loader.load()

    print("✂️ Step 2: Splitting document into smaller chunks...")
    text_splitter = CharacterTextSplitter(chunk_size=200, chunk_overlap=50, separator="\n")
    splits = text_splitter.split_documents(docs)
    print(f"   Created {len(splits)} chunks.")

    print("🧠 Step 3: Embedding chunks and storing in ChromaDB vector store...")
    # This creates a local in-memory vector database
    vectorstore = Chroma.from_documents(documents=splits, embedding=OpenAIEmbeddings())
    # Convert it into a retriever that will fetch the most relevant chunks based on a query
    retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

    print("🔗 Step 4: Setting up the RAG chain...")
    # Define how the LLM should answer the question using the context
    template = """Answer the question based ONLY on the following context:
{context}

Question: {question}
"""
    prompt = ChatPromptTemplate.from_template(template)
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    # The LangChain Expression Language (LCEL) chain
    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return rag_chain

if __name__ == "__main__":
    sample_file = "sample.txt"
    if not os.path.exists(sample_file):
        print(f"Error: {sample_file} not found. Please create it first.")
        sys.exit(1)
        
    chain = setup_rag_pipeline(sample_file)
    print("\n✅ RAG Pipeline ready! You can now ask questions about the 'ACME Smart Toaster'.")
    print("Type 'exit' to quit.\n")
    
    while True:
        try:
            question = input("🤔 Ask a question: ")
            if question.lower() in ['exit', 'quit']:
                break
                
            print("🤖 Thinking...")
            response = chain.invoke(question)
            print(f"\n💡 Answer: {response}\n")
        except KeyboardInterrupt:
            break
