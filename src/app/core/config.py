"""
src/app/core/config.py
----------------------------------------------------------------------
集中读取 .env 里的环境变量，提供全局 settings 单例。

设计要点（来自 spec NF2 / NF6）：
  1. OPENAI_API_KEY 缺失 → 启动直接抛错，**不静默跑空**
  2. 启动时由 main.py 调用 `probe_redis()` 探测一次，结果写回
     `settings.redis_available`，业务调用方只读这个开关，不在
     业务路径里 try/except redis client。
"""

from __future__ import annotations

from functools import lru_cache

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class ImproperlyConfigured(Exception):
    """关键环境变量缺失时抛出，让服务在启动期就失败，而不是跑到一半才报。"""


class Settings(BaseSettings):
    """应用配置。所有字段都从 .env 或环境变量读取。"""

    # ---- 应用自身 ----
    app_name: str = "DeepAgents Learning"
    app_env: str = "dev"
    app_host: str = "0.0.0.0"
    app_port: int = 8000

    # ---- MySQL ----
    # 形如：mysql+aiomysql://user:pass@host:3306/db?charset=utf8mb4
    database_url: str = Field(..., description="MySQL async 连接串（必填）")

    # ---- Redis ----
    redis_url: str = Field(default="redis://localhost:6379/0")
    # 由 main.py 在 startup 时填充，业务方只读不写
    redis_available: bool = False

    # ---- LLM（OpenAI 兼容协议） ----
    openai_api_key: str = Field(default="")
    openai_base_url: str = Field(default="https://api.deepseek.com/v1")
    openai_model: str = Field(default="deepseek-chat")

    # ---- JWT ----
    jwt_secret_key: str = Field(..., min_length=16, description="JWT 签名密钥（必填）")
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 15
    refresh_token_expire_days: int = 7

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    @model_validator(mode="after")
    def _check_required_llm(self) -> "Settings":
        """
        NF2: OPENAI_API_KEY 缺失时硬失败。
        学习项目如果让 agent 静默返回空字符串，会误导学习者，
        所以宁可启动就报错，把"没配 key"变成显式错误。
        """
        if not self.openai_api_key or self.openai_api_key.startswith("sk-your-"):
            raise ImproperlyConfigured(
                "OPENAI_API_KEY 未配置。请复制 .env.example 为 .env 并填入真实 key。"
            )
        return self


@lru_cache
def get_settings() -> Settings:
    """
    全局单例。用 lru_cache 保证整个进程里 settings 只构造一次，
    避免重复读 .env / 重复校验。
    """
    return Settings()  # type: ignore[call-arg]


# 便捷别名：模块导入即可用 settings
settings = get_settings()
