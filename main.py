import os
from dotenv import load_dotenv
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

load_dotenv()  # Load variables from .env if present
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage, HumanMessage
from langchain_ollama import ChatOllama


# Step 1: Define State

class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


# Step 2: Initialize StateGraph
graph_builder = StateGraph(State)

# Step 3: Initialize chat model
def build_llm():
    provider = os.getenv("MODEL_PROVIDER", "ollama").lower()
    model_name = os.getenv(
        "MODEL_NAME",
        "gemini-1.5-flash" if provider == "google" else "llama3:8b",
    )

    if provider == "google":
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError(
                "GOOGLE_API_KEY is required when MODEL_PROVIDER=google."
            )
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
        except ImportError as exc:
            raise ImportError(
                "Missing dependency 'langchain-google-genai'. "
                "Install with: pip install langchain-google-genai"
            ) from exc
        return ChatGoogleGenerativeAI(model=model_name, google_api_key=api_key)

    if provider == "ollama":
        base_url = os.getenv("OLLAMA_BASE_URL")
        if base_url:
            return ChatOllama(model=model_name, base_url=base_url)
        return ChatOllama(model=model_name)

    raise ValueError("MODEL_PROVIDER must be 'ollama' or 'google'.")


llm = build_llm()

# Step 4: Define chatbot function
def chatbot(state: State) -> State:
    response = llm.invoke(state["messages"])
    return {"messages": [response]}


# Step 5: Add transitions to the graph
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

# Step 6: Compile the graph
graph = graph_builder.compile()


# Step 7: Stream updates
def stream_graph_updates(user_input: str):    
    state = {"messages": [HumanMessage(content=user_input)]}
    for event in graph.stream(state):
        for value in event.values():
            print("Assistant:", value["messages"][-1].text)


# Run chatbot in a loop
if __name__ == "__main__":
    while True:
        try:
            user_input = input("User: ")
            if user_input.lower() in ["quit", "exit", "q"]:
                print("Goodbye!")
                break

            stream_graph_updates(user_input)
        except Exception as e:
            print(f"An error occurred: {e}")
            break
