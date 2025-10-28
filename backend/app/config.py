import os
from typing import List
from pydantic_settings import BaseSettings
from pydantic import model_validator, Field

class Settings(BaseSettings):
    # 应用配置
    PROJECT_NAME: str = "球迷聚点API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # 环境判断
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = ENVIRONMENT == "development"

    # 数据库配置
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql+asyncpg://postgres:password@postgres:5432/fan_spots"
    )

    # Redis配置
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://:password@redis:6379")

    # JWT配置
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_DAYS: int = 7

    # --- CORS 配置 ---

    # 1. 定义一个字段来接收环境变量中的 *字符串*
    # Pydantic 会自动从环境变量 "CORS_ORIGINS_EXTRA" 加载
    CORS_ORIGINS_EXTRA: str = ""

    # 2. 定义你的默认 CORS 列表
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "https://localhost",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
    ]

    # 3. 使用 model_validator 来合并列表
    @model_validator(mode='after')
    def _merge_cors_origins(self) -> 'Settings':
        if self.CORS_ORIGINS_EXTRA:
            # 解析逗号分隔的字符串
            extra_origins = [origin.strip() for origin in self.CORS_ORIGINS_EXTRA.split(',')]
            # 将解析出的来源添加到默认列表中
            self.CORS_ORIGINS.extend(extra_origins)
        return self

    # --- 结束 CORS 配置 ---

    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings()