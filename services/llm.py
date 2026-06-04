from langchain_mistralai import ChatMistralAI
from config import MISTRAL_API_KEY

llm = ChatMistralAI(
    api_key=MISTRAL_API_KEY,
    model="mistral-small-2506",
    temperature=0
)

def get_chain(prompt, parser=None, setup=None):
    try:
        if parser:
            chain = prompt | llm | parser
        elif setup:
            chain = setup | prompt | llm
        else:
            chain = prompt | llm
        return chain
    except Exception as e:
        raise Exception(f"Error creating chain: {e}")