# state.py

from typing import TypedDict, Optional


class PoohState(TypedDict):

    user_input: str

    mode: Optional[str]

    decision: Optional[str]

    response: Optional[str]