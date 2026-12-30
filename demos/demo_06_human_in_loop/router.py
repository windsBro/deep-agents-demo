"""
demos/demo_06_human_in_loop/router.py
----------------------------------------------------------------------
POST /api/agents/06/chat   — 首聊（可能被中断）
POST /api/agents/06/resume — 人审批后继续
"""

from __future__ import annotations

from typing import Annotated, Any

from fastapi import APIRouter, Depends
from langgraph.types import Command
from pydantic import BaseModel, Field

from app.api.deps import get_current_user
from app.models.user import User
from demos.demo_06_human_in_loop.agent import build_agent

router = APIRouter()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    thread_id: str = Field(default="demo-06")


class ResumeRequest(BaseModel):
    thread_id: str
    approved: bool


class ChatResponse(BaseModel):
    reply: str
    interrupted: bool
    interrupt_detail: str | None = None
    triggered_by: str


_agent = build_agent()


@router.post("/chat", response_model=ChatResponse)
async def chat(
    body: ChatRequest,
    user: Annotated[User, Depends(get_current_user)],
) -> ChatResponse:
    config = {"configurable": {"thread_id": body.thread_id}}
    result: dict[str, Any] = await _agent.ainvoke(
        {"messages": [("user", body.message)]},
        config=config,
    )
    interrupts = result.get("__interrupt__", [])
    interrupted = bool(interrupts)
    detail = None
    if interrupts:
        detail = str(interrupts[0].value if hasattr(interrupts[0], "value") else interrupts[0])
    reply = result["messages"][-1].content
    return ChatResponse(
        reply=reply,
        interrupted=interrupted,
        interrupt_detail=detail,
        triggered_by=user.username,
    )


@router.post("/resume", response_model=ChatResponse)
async def resume(
    body: ResumeRequest,
    user: Annotated[User, Depends(get_current_user)],
) -> ChatResponse:
    config = {"configurable": {"thread_id": body.thread_id}}
    decision_type = "approve" if body.approved else "reject"
    result: dict[str, Any] = await _agent.ainvoke(
        Command(resume={
            "decisions": [
                {"type": decision_type, "name": "write_file"}
            ]
        }),
        config=config,
    )
    reply = result["messages"][-1].content
    return ChatResponse(
        reply=reply,
        interrupted=False,
        triggered_by=user.username,
    )
