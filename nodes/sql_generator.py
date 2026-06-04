"""Generate SQL from a natural language question using the LLM.

This node constructs the SQL prompt using `SQL_PROMPT`, invokes the
LLM, and returns the original `state` augmented with either an
`sql` key (on success) or an `sql_error` key (on failure).

The function is defensive: it validates inputs, handles LLM errors,
and avoids raising raw exceptions so the workflow can surface
friendly error messages.
"""

from typing import Dict, Any
import logging

from services.llm import get_chain
from langchain_core.output_parsers import StrOutputParser
from prompts.sql_prompt import SQL_PROMPT
from langchain_core.prompts import PromptTemplate

logger = logging.getLogger(__name__)


def sql_generator(state: Dict[str, Any]) -> Dict[str, Any]:
    """Create SQL for `state["question"]` using the configured LLM.

    Args:
        state: workflow state dict that must contain a non-empty
            `question` string.

    Returns:
        A new state dict with either `sql` (string) on success or
        `sql_error` (string) describing the failure.
    """

    # Validate input shape early and return a clear error key rather
    # than raising an exception which could halt the whole workflow.
    question = state.get("question")
    if not isinstance(question, str) or not question.strip():
        msg = "Invalid or missing 'question' in state"
        logger.warning(msg)
        return {**state, "sql_error": msg}

    prompt = SQL_PROMPT + f"\nQuestion: {question}\nSQL:"

    try:
        prompt = prompt = PromptTemplate.from_template(prompt)

        parser = StrOutputParser()
        chain = get_chain(prompt, parser=parser)
        res = chain.invoke({**state})
    except Exception as exc:
        # LLM invocation failed (network, API, etc.). Log and return
        # a friendly error description in the state so downstream
        # nodes can decide how to handle it.
        logger.exception("LLM invocation failed for SQL generation")
        return {**state, "sql_error": f"LLM error: {exc}"}

    return {**state, "sql": res}