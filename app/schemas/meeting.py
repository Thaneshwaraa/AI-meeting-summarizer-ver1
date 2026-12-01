from typing import List

from pydantic import BaseModel


class ActionItem(BaseModel):
    task: str
    assigned_to: str
    deadline: str


class MeetingSummary(BaseModel):
    summary: str
    key_points: List[str]
    decisions: List[str]
    action_items: List[ActionItem]
