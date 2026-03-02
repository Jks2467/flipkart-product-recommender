from flipkart.config import Config
from langchain_postgres import PGVector
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from flipkart.data_converter import DataConverter

class Dataingestion:
    def __init__(self):
        self.embedding_model = OpenAIEmbeddings(model=Config.EMBEDDING_MODEL,
                                                base_url=Config.LLM_URI,
                                                openai_api_key="Docker")
        db_name = Config.DATABASE_NAME
        username = Config.DB_USERNAME
        password = Config.DB_PASSWORD
        db_string = f"postgresql+psycopg://{username}:{password}@localhost:5432/{db_name}"
        
        self.vectorstore = PGVector(connection=db_string,
                                    embeddings=self.embedding_model,
                                    collection_name="flipkart_vectorstore")

    def ingest_data(self, load_existing=True):
        if load_existing == True:
            return self.vectorstore
        
        data_path = 'flipkart_product_review.csv'
        
        docs = DataConverter(data_path).convert()

        self.vectorstore.add_documents(docs)

        return self.vectorstore


if __name__ == "__main__":
    ingestor = Dataingestion()
    ingestor.ingest_data(load_existing=False)