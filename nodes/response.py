from services.llm import get_chain
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate



def response_node(state):

    if state["route"] == "sql":
        prompt = f"""
Convert SQL result into human readable answer.
Rules:
- Do NOT add any formatting (no markdown, no bold, no asterisks)
- Do NOT add interpretation or commentary
- Do NOT add extra words beyond what is necessary
- Keep the response short and factual
- Use only the provided data
- If the result is a number, return a single sentence stating it

Input:
Question: {state['question']}
Result: {state['sql_result']}

Output format example:
The total revenue this month is 620.00.
"""
    else:
        context = "\n\n".join(
    doc.page_content for doc in state.get("docs", []) if hasattr(doc, "page_content")
)

        prompt = f"""
You are a strict QA system.

Rules:
- Use ONLY the information in the context
- Do NOT add new information
- Do NOT explain beyond what is necessary
- Do NOT use bullet points or formatting
- Do NOT add headings or extra commentary
- If answer is not explicitly in context, say: "Not found in context"

Return ONLY 1–3 short sentences.

Context:
{context}

Question:
{state['question']}

Answer:
"""
    prompt = prompt = PromptTemplate.from_template(prompt)
    parser = StrOutputParser()
    chain = get_chain(prompt, parser=parser)
    res = chain.invoke(state)

    return {**state, "answer": res}