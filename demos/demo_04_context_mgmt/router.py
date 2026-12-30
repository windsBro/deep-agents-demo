"""
demos/demo_04_context_mgmt/router.py
----------------------------------------------------------------------
POST /api/agents/04/chat
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app.api.deps import get_current_user
from app.models.user import User
from demos.demo_04_context_mgmt.agent import build_agent

router = APIRouter()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    reply: str
    triggered_by: str


_agent = build_agent()


@router.post("/chat", response_model=ChatResponse)
async def chat(
    body: ChatRequest,
    user: Annotated[User, Depends(get_current_user)],
) -> ChatResponse:
    result = await _agent.ainvoke({"messages": [("user", body.message)]})
    return ChatResponse(
        reply=result["messages"][-1].content,
        triggered_by=user.username,
    )
