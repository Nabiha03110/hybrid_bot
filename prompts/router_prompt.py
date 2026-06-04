ROUTER_PROMPT = """
Classify query:

SQL:
- customers
- orders
- revenue
- counts

VECTOR:
- policies
- FAQs
- explanations

Return JSON:
{
 "route":"sql|vector"
}

Query:
{query}
"""