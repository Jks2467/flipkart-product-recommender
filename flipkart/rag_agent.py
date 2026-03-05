from flipkart.config import Config
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langchain.tools import tool

def build_retriever(retriever):

    @tool
    def retriever_tool(query: str) -> str:
        """
        Retrieve top products based on user query
        """

        docs = retriever.similarity_search(query, k=5)
        return "\n".join([doc.page_content for doc in docs])
    return retriever_tool


class RAGAgentBuilder:
    def __init__(self, vector_store):
        self.vector_store = vector_store
        self.model = ChatOpenAI(model=Config.LLM_MODEL, base_url=Config.LLM_URI, openai_api_key="Docker")

    def build_agent(self):
        retriever = self.vector_store.as_retriever(search_kwargs={"k": 3})
        flipkart_tool = build_retriever(retriever=retriever)

        agent = create_agent(
            model=self.model,
            tools=[flipkart_tool],
            system_prompt="""            
            You are a ecommerce bot, answering product related queries based on reviews and title.
            To find relavent answers always use flipkart_tool.
            If you do not know the answer just return - I'm sorry I dont know the answer
            """,
            checkpointer = InMemorySaver(),
            middleware = [SummarizationMiddleware(
                model=self.model,
                trigger=('messages',10),
                keep=('messages', 4)
            )]
            )

        return agent