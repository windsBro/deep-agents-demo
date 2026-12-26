"""
demos/demo_01_todo/router.py
----------------------------------------------------------------------
把 demo_01 的 agent 挂到 FastAPI 上。
路由：POST /api/agents/01/chat
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app.api.deps import get_current_user
from app.models.user import User
from demos.demo_01_todo.agent import build_agent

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
    """
    用当前登录用户的身份调用 demo_01 agent。

    注意：跟 demo_00 几乎一样，区别只在 _agent 是 demo_01 的实例。
    这就是"每个 demo 共享宿主平台、只换 agent 实现"的设计价值。
    """
    result = await _agent.ainvoke(
        {"messages": [("user", body.message)]},
    )
    reply = result["messages"][-1].content
    return ChatResponse(reply=reply, triggered_by=user.username)
