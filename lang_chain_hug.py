# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# # Load API key from .env
# load_dotenv()
# # Connect Gemini model through LangChain

# # temperature=0 requests less randomness in the output.
# llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=0)# Send a question to the model
# user_input = input('Enter Your Question :').strip()
# response = llm.invoke(user_input)# Display generated answer / Invoke Produces response from the LLM
# print(response)



# #              CHAIN CODE
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# load_dotenv()

# # Step 1: Connect the model
# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite"
# )

# # Step 2: Create a reusable prompt
# prompt = ChatPromptTemplate.from_template(
#     "Explain {topic} in 3 simple points."
# )

# # Step 3: Convert LLM output into string
# parser = StrOutputParser()

# # Step 4: Connect all components
# chain = prompt | llm | parser

# # Step 5: Execute the chain
# result = chain.invoke({"topic": "Deep Learning"})

# print(result)




# # #                  TOOL
# # from langchain_core.tools import tool

# # # Step 1: Create a tool using a Python function
# # @tool
# # def add_numbers(a: int, b: int) -> int:
# #     """Add two numbers and return the result."""
# #     return a + b

# # # Step 2: Execute the tool directly
# # result = add_numbers.invoke({
# #     "a": 10,
# #     "b": 20
# # })

# # print(result)



# # #                  AGENT
# # from dotenv import load_dotenv
# # from langchain_google_genai import ChatGoogleGenerativeAI
# # from langchain.agents import create_agent
# # from langchain_core.tools import tool

# # load_dotenv()

# # # Step 1: Create a tool
# # @tool
# # def add_numbers(a: int, b: int) -> int:
# #     """Add two integer numbers."""
# #     return a + b

# # # Step 2: Connect Gemini
# # llm = ChatGoogleGenerativeAI(
# #     model="gemini-3.5-flash-lite",
# #     temperature=0
# # )

# # # Step 3: Create agent with available tools
# # agent = create_agent(
# #     model=llm,
# #     tools=[add_numbers],
# #     system_prompt="Use the calculator tool for addition."
# # )

# # # Step 4: Ask a question
# # result = agent.invoke({
# #     "messages": [
# #         {
# #             "role": "user",
# #             "content": "Add 15 and 25"
# #         }
# #     ]
# # })

# # # Step 5: Display the final response
# # print(result["messages"][-1].content)


# #              Using a Hugging Face Model with LangChain
# from transformers import pipeline
# from langchain_huggingface import HuggingFacePipeline

# # Step 1: Load a pretrained model
# generator = pipeline(
#     task="text-generation",
#     model="google/flan-t5-small",
#     max_new_tokens=100
# )

# # Step 2: Connect model with LangChain
# llm = HuggingFacePipeline(
#     pipeline=generator
# )

# # Step 3: Send a prompt
# response = llm.invoke(
#     "Explain artificial intelligence in one sentence."
# )

# print(response)


# # Generating Word Embeddings
# from langchain_huggingface import HuggingFaceEmbeddings

# # Step 1: Load embedding model
# embeddings = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-MiniLM-L6-v2"
# )

# # Step 2: Convert text into numerical vectors
# vector = embeddings.embed_query(
#     "Python is a programming language"
# )

# # Step 3: Print first 5 vector values
# print(vector[:5])

# # Step 4: Print total vector dimensions
# print(len(vector))


# #     Semantic Search Using LangChain

# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_core.vectorstores import InMemoryVectorStore

# # Step 1: Load embedding model
# embeddings = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-MiniLM-L6-v2"
# )

# # Step 2: Create sample documents
# documents = [
#     "Python is used for programming.",
#     "Machine Learning helps computers learn from data.",
#     "Mango is a tropical fruit.",
#     "Deep Learning uses neural networks."
# ]

# # Step 3: Create vector store
# vector_store = InMemoryVectorStore(embeddings)

# # Step 4: Store documents as embeddings
# vector_store.add_texts(documents)

# # Step 5: Search by meaning
# # k=2 means the semantic search returns the top 2 most relevant documents matching the user's query.
# results = vector_store.similarity_search(
#     "How do computers learn from data?",
#     k=2
# )

# # Step 6: Print matching documents
# for doc in results:
#     print(doc.page_content)


# #    Creating a Simple Gemini Chatbot

# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()

# # Step 1: Connect LLM
# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite"
# )

# # Step 2: Store conversation messages
# history = []

# '''

# [

# {
#         "role": "user",
#         "content": user_input
#     },

#     {
#         "role": "assistant",
#         "content": response.content
#     },




# ]
# '''

# # Step 3: Start chatbot
# while True:

#     user_input = input("You: ")

#     if user_input.lower() == "exit":
#         break

#     # Step 4: Add user message to history
#     history.append({
#         "role": "user",
#         "content": user_input
#     })

#     # Step 5: Generate answer using conversation history
#     response = llm.invoke(history)

#     print("Bot:", response.content[0].text)

#     # Step 6: Store assistant response
#     history.append({
#         "role": "assistant",
#         "content": response.content
#     })

# #    Text Summarization Using LangChain
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# load_dotenv()

# # Step 1: Connect Gemini
# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite"
# )

# # Step 2: Create summarization prompt
# prompt = ChatPromptTemplate.from_template(
#     "Summarize the following text in 2 simple sentences:\n{text}"
# )

# # Step 3: Build chain
# chain = prompt | llm | StrOutputParser()

# # Step 4: Input text
# text = """
# Artificial Intelligence allows machines to perform
# tasks that normally require human intelligence.

# Machine Learning is a subset of AI that learns
# patterns from data.

# Deep Learning uses neural networks to learn
# complex patterns.
# """

# # Step 5: Generate summary
# summary = chain.invoke({
#     "text": text
# })

# print(summary)


# Simple RAG Question-Answering System

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Step 1: Connect Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Step 2: Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Step 3: Create documents
documents = [
    "Python is a programming language.",
    "Machine Learning learns patterns from data.",
    "Deep Learning uses artificial neural networks.",
    "Pandas is used for data analysis in Python."
]

# Step 4: Store document embeddings
vector_store = InMemoryVectorStore.from_texts(
    documents,
    embedding=embeddings
)

# Step 5: Accept user question
question = input("Enter your question: ")

# Step 6: Retrieve relevant documents
results = vector_store.similarity_search(
    question,
    k=2
)

# Step 7: Combine retrieved documents
context = "\n".join(
    doc.page_content for doc in results
)

# Step 8: Create question-answering prompt
prompt = ChatPromptTemplate.from_template(
    """
    Answer using only the context below.

    If the answer is not in the context, say:
    "I don't know based on the provided context."

    Context:
    {context}

    Question:
    {question}
    """
)

# Step 9: Build LangChain workflow
chain = prompt | llm | StrOutputParser()

# Step 10: Generate final answer
answer = chain.invoke({
    "context": context,
    "question": question
})

print("Answer:", answer)