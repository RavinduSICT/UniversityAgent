"""LangGraph state machine for University Survival AI."""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from agents import (
    OFF_TOPIC_REPLY, gatekeeper_agent, category_agent, professor_agent,
    detective_agent, roast_agent, motivation_agent, planner_agent,
)

class SurvivalState(TypedDict):
    problem: str
    urgency: str
    roast_level: str
    scope: str
    category: str
    professor: str
    detective: str
    roast: str
    motivation: str
    plan: str
    response: str

def gatekeeper(state: SurvivalState) -> dict:
    return {"scope": gatekeeper_agent(state["problem"])}

def off_topic(state: SurvivalState) -> dict:
    return {"response": OFF_TOPIC_REPLY}

def categorize(state: SurvivalState) -> dict:
    return {"category": category_agent(state["problem"])}

def professor(state: SurvivalState) -> dict:
    return {"professor": professor_agent(state["problem"], state["urgency"])}

def detective(state: SurvivalState) -> dict:
    return {"detective": detective_agent(state["problem"])}

def roast(state: SurvivalState) -> dict:
    return {"roast": roast_agent(state["problem"], state["roast_level"])}

def motivate(state: SurvivalState) -> dict:
    return {"motivation": motivation_agent(state["problem"])}

def plan(state: SurvivalState) -> dict:
    return {"plan": planner_agent(
        state["problem"], state["urgency"], state["category"],
        state["professor"], state["detective"], state["motivation"]
    )}

def assemble(state: SurvivalState) -> dict:
    report = (
        "## 🧑‍🏫 Professor's reality check\\n" + state["professor"] + "\\n\\n"
        "## 🕵️ Detective's verdict\\n" + state["detective"] + "\\n\\n"
        "## 🔥 Friendly roast\\n" + state["roast"] + "\\n\\n"
        "## 💪 A little motivation\\n" + state["motivation"] + "\\n\\n"
        + state["plan"]
    )
    return {"response": report}

def route_scope(state: SurvivalState) -> str:
    return "university" if state["scope"] == "University" else "other"

builder = StateGraph(SurvivalState)
builder.add_node("gatekeeper", gatekeeper)
builder.add_node("off_topic", off_topic)
builder.add_node("categorize", categorize)
builder.add_node("professor", professor)
builder.add_node("detective", detective)
builder.add_node("roast", roast)
builder.add_node("motivate", motivate)
builder.add_node("planner", plan)
builder.add_node("assemble", assemble)

builder.add_edge(START, "gatekeeper")
builder.add_conditional_edges("gatekeeper", route_scope,
                              {"university": "categorize", "other": "off_topic"})
builder.add_edge("off_topic", END)
builder.add_edge("categorize", "professor")
# Independent specialist nodes run as separate graph branches.
builder.add_edge("professor", "detective")
builder.add_edge("detective", "roast")
builder.add_edge("roast", "motivate")
builder.add_edge("motivate", "planner")
builder.add_edge("planner", "assemble")
builder.add_edge("assemble", END)
graph = builder.compile()

def run_workflow(problem: str, urgency: str = "Very urgent",
                 roast_level: str = "Medium") -> SurvivalState:
    initial: SurvivalState = {
        "problem": problem, "urgency": urgency, "roast_level": roast_level,
        "scope": "", "category": "", "professor": "", "detective": "",
        "roast": "", "motivation": "", "plan": "", "response": "",
    }
    return graph.invoke(initial)
