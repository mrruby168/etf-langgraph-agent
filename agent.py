from langgraph.graph import StateGraph
from langchain_openai import ChatOpenAI
from typing import TypedDict

# ---- STATE ----
class AgentState(TypedDict):
    input: str
    output: dict

# ---- MODEL ----
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# ---- NODE ----
def etf_analysis(state: AgentState):
    prompt = f"""
You are a financial intelligence agent.

Analyze ETF fund flows and return JSON ONLY in this format:

{{
  "title": "Daily ETF Flow Report",
  "summary": "...",
  "metrics": {{
    "btc_etf_flow": "...",
    "eth_etf_flow": "...",
    "trend": "Bullish | Bearish | Neutral"
  }},
  "confidence": 0.0
}}

User request:
{state["input"]}
"""
    response = llm.invoke(prompt)
    return {"output": response.content}

# ---- GRAPH ----
graph = StateGraph(AgentState)
graph.add_node("analyze", etf_analysis)
graph.set_entry_point("analyze")
graph.set_finish_point("analyze")

app = graph.compile()
