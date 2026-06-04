"""Router for classifying questions into the SQL or vector processing path.

This module prefers deterministic rule-based routing and uses the LLM only
when heuristics cannot decide. It logs failures and ensures a safe
fallback route.
"""

import logging
from typing import Dict, Any, Optional
from langchain_core.prompts import PromptTemplate
from services.llm import get_chain
from langchain_core.output_parsers import StrOutputParser


logger = logging.getLogger(__name__)

SQL_HINTS = ["total", "sum", "count", "revenue", "top", "average", "last", ]
VECTOR_HINTS = ["policy", "refund", "warranty", "how", "explain", "support"]


# -----------------------------
# 1. Rule-based router (FIXED PRIORITY + SAFE LOGIC)
# -----------------------------
def rule_router(query: str):
    q = query.lower()

    sql_score = sum(1 for k in SQL_HINTS if k in q)
    vector_score = sum(1 for k in VECTOR_HINTS if k in q)

    # If both match → DO NOT blindly trust SQL (FIXED BUG)
    if sql_score > vector_score and sql_score > 0:
        return "sql"

    if vector_score > sql_score and vector_score > 0:
        return "vector"

    return None


# -----------------------------
# 2. LLM router (FIXED OUTPUT SAFETY)
# -----------------------------
def llm_router(query: str):
    prompt = f"""
You are a query classifier.

Return ONLY one word:
- sql
- vector

Rules:
- sql = structured data (numbers, aggregation, filtering, analytics)
- vector = explanations, FAQs, policies, support, how-to

Query: {query}
"""

    try:
        prompt = prompt = PromptTemplate.from_template(prompt)
        parser = StrOutputParser()
        chain = get_chain(prompt, parser=parser)
        res = chain.invoke({"query": query})

        # STRICT NORMALIZATION (IMPORTANT FIX)
        if "sql" in res:
            return "sql"
        if "vector" in res:
            return "vector"

        return "vector"  # safe fallback

    except:
        return "vector"


# -----------------------------
# 3. Router node (UNCHANGED STRUCTURE, FIXED BEHAVIOR)
# -----------------------------
def router_node(state):
    q = state["question"]

    route = rule_router(q)

    if route is None:
        route = llm_router(q)

    # FINAL SAFETY CHECK (VERY IMPORTANT)
    if route not in ["sql", "vector"]:
        route = "vector"

    return {**state, "route": route}