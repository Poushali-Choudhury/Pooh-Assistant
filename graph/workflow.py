# workflow.py

from langgraph.graph import StateGraph, END

from graph.state import PoohState

from graph.nodes import (
    supervisor_node,
    tutor_node,
    task_node,
    memory_node
)

workflow = StateGraph(PoohState)

# Nodes
workflow.add_node("supervisor", supervisor_node)

workflow.add_node("tutor", tutor_node)

workflow.add_node("task", task_node)

workflow.add_node("memory", memory_node)

# Entry
workflow.set_entry_point("supervisor")


# Routing Logic
def router(state):

    decision = state["decision"]

    if decision == "tutor":
        return "tutor"

    elif decision == "task":
        return "task"

    elif decision == "memory":
        return "memory"

    return END


workflow.add_conditional_edges(
    "supervisor",
    router
)

# Finish
workflow.add_edge("tutor", END)

workflow.add_edge("task", END)

workflow.add_edge("memory", END)

graph = workflow.compile()