"""
demos/00_hello/router.py
----------------------------------------------------------------------
把 00_hello 的 agent 挂到 FastAPI 上。

路由：POST /api/agents/00/chat
鉴权：必须带 Bearer access token（用我们前面实现的 get_current_user）
"""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app.api.deps import get_current_user
from app.models.user import User
from demos.demo_00_hello.agent import build_agent

router = APIRouter()


class ChatRequest(BaseModel):
    """POST /api/agents/00/chat 入参。"""
    message: str = Field(min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    """响应：agent 文本 + 是哪个用户触发的。"""
    reply: str
    triggered_by: str


# agent 全局只构造一次（lru_cache 已经在 build_chat_model 里保证）
_agent = build_agent()


@router.post("/chat", response_model=ChatResponse)
async def chat(
    body: ChatRequest,
    user: Annotated[User, Depends(get_current_user)],
) -> ChatResponse:
    """
    用当前登录用户的身份调用 00_hello agent。

    学习重点：这里就是"真实 Web 后端里调 agent"的最小例子：
      - 路由层拿 JWT 用户
      - 业务层调用 agent
      - 把 agent 文本回给前端
    """
    result = await _agent.ainvoke(
        {"messages": [("user", body.message)]},
    )
    reply = result["messages"][-1].content
    return ChatResponse(reply=reply, triggered_by=user.username)
