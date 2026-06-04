from langgraph.graph import StateGraph, END
from state import State

from nodes.router import router_node
from nodes.sql_generator import sql_generator
from nodes.sql_executor import sql_executor
from nodes.vector_retriever import vector_retriever
from nodes.response import response_node

graph = StateGraph(State)

graph.add_node("router", router_node)
graph.add_node("sql_gen", sql_generator)
graph.add_node("sql_exec", sql_executor)
graph.add_node("vector", vector_retriever)
graph.add_node("answer", response_node)

graph.set_entry_point("router")


def route_decision(state):
    return state["route"]


graph.add_conditional_edges(
    "router",
    route_decision,
    {
        "sql": "sql_gen",
        "vector": "vector"
    }
)

graph.add_edge("sql_gen", "sql_exec")
graph.add_edge("sql_exec", "answer")
graph.add_edge("vector", "answer")

graph.add_edge("answer", END)

app_graph = graph.compile()