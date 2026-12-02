
from typing import TypedDict, Optional


class AgentState(TypedDict):

    task: str
    task_type: Optional[str]
    result: Optional[str]
    status: Optional[str]
