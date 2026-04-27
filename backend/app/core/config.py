from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "ConfigForge AI"
    openrouter_api_key: str | None = Field(default=None, alias="OPENROUTER_API_KEY")
    openrouter_model: str = Field(default="openai/gpt-4o-mini", alias="OPENROUTER_MODEL")
    generation_mode: str = Field(default="quality", alias="GENERATION_MODE")
    demo_offline_mode: bool = Field(default=False, alias="DEMO_OFFLINE_MODE")

    @property
    def offline_mode(self) -> bool:
        return self.demo_offline_mode or not self.openrouter_api_key


settings = Settings()
