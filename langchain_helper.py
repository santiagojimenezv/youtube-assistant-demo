from langchain_community.document_loaders import YoutubeLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

load_dotenv()

embeddings = OpenAIEmbeddings()

video_url = "https://www.youtube.com/watch?v=RaoSYGifhzc"

def create_vectorDB_from_youtube_url(video_url: str) -> FAISS:
    loader = YoutubeLoader.from_youtube_url(video_url, language=["es", "es-419"])
    transcript = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs = text_splitter.split_documents(transcript)

    db = FAISS.from_documents(docs, embeddings)

    return db

def generate_answer(db, query, k=3):
    docs = db.similarity_search(query, k=k)
    docs_page_content = " ".join(d.page_content for d in docs)

    llm = ChatOpenAI(model="gpt-5-nano", temperature=0.1)
    prompt = PromptTemplate.from_template(
        """
        You are a helpful assistant that can answer questions about YouTube videos 
        based on the video's transcript.

        Answer the following question: {question}
        By searching the following video transcript: {docs}

        Only use the factual information from the transcript to answer the question.

        If you feel like you don't have enough information to answer the question, say "I don't know".

        Your answers should be verbose and detailed.
        """
    )
    chain = prompt | llm
    answer = chain.invoke({"question": query, "docs": docs_page_content})
    return answer.content, docs



if __name__ == "__main__":
    db = create_vectorDB_from_youtube_url(video_url = "https://www.youtube.com/watch?v=RaoSYGifhzc")
    print(generate_answer(db, "¿Cuál es el tema principal del video?")[0])