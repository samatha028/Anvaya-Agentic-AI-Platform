
from langgraph.graph import StateGraph, START, END

from backend.agents.agent_state import AgentState
from backend.agents.agent_nodes import (
    classify_task_node,
    execute_task_node
)


workflow = StateGraph(AgentState)

# Add agent nodes
workflow.add_node(
    "classify_task",
    classify_task_node
)

workflow.add_node(
    "execute_task",
    execute_task_node
)

# Define workflow connections
workflow.add_edge(START, "classify_task")

workflow.add_edge(
    "classify_task",
    "execute_task"
)

workflow.add_edge("execute_task", END)

# Compile LangGraph
agent_graph = workflow.compile()


def run_agent(task: str):

    initial_state = {
        "task": task,
        "task_type": None,
        "result": None,
        "status": None
    }

    return agent_graph.invoke(initial_state)
