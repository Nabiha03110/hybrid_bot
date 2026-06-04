"""API entrypoint for the chatbot service.

This module exposes a single `/chat` endpoint which forwards the
incoming question to the application workflow. It includes basic
validation and error handling so failures return proper HTTP errors
instead of crashing on import or during runtime.
"""

import logging

from fastapi import FastAPI, HTTPException
import uvicorn
from pydantic import BaseModel
from typing import Any, Dict

from graph.workflow import app_graph


logger = logging.getLogger(__name__)
app = FastAPI()


class Query(BaseModel):
    """Request model for `/chat` endpoint.

    Attributes:
        question: The user-provided natural language query.
    """

    question: str


@app.post("/chat")
def chat(q: Query) -> Any:
    """Handle chat requests by invoking the application graph.

    Returns the workflow result on success. On unexpected errors,
    returns an HTTP 500 with a concise error message.
    """

    try:
        result: Dict[str, Any] = app_graph.invoke({"question": q.question})
        return result
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Internal error: {str(exc)}")


if __name__ == "__main__":
    # Run the server only when executed as a script (prevents running
    # the server on import which breaks many tooling and test setups).
    uvicorn.run(app, host="127.0.0.1", port=8000)