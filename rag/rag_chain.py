from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
from langsmith import traceable  

# Load .env environment variables
load_dotenv()

# Initialize OpenAI components
embeddings = OpenAIEmbeddings()
llm = ChatOpenAI(model="gpt-4", temperature=0.3)

@traceable(name="Load RAG Chain")  
def load_rag_chain(index_path: str) -> RetrievalQA:
    """
    Load FAISS index and create a RetrievalQA chain with OpenAI LLM.

    Args:
        index_path (str): Path to saved FAISS index folder.

    Returns:
        RetrievalQA: LangChain RAG chain ready to answer queries.
    """
    vectorstore = FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)

    # Create retriever interface from vectorstore
    retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 5})

    # Create RetrievalQA chain with retriever and OpenAI LLM
    qa_chain = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)

    return qa_chain


@traceable(name="Get Answer") 
def get_answer(qa_chain: RetrievalQA, query: str) -> str:
    """
    Query the RAG chain and get an answer.

    Args:
        qa_chain (RetrievalQA): The initialized RAG chain.
        query (str): User question.

    Returns:
        str: The generated answer text.
    """
    answer = qa_chain.run(query)
    return answer
