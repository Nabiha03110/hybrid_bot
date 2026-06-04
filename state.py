from typing import TypedDict, List, Optional

class State(TypedDict):
    question: str
    route: str

    sql: Optional[str]
    sql_result: Optional[str]

    docs: Optional[List[str]]
    answer: Optional[str]