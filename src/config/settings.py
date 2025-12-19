from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class LLMConfig(BaseSettings):
    """LLM configuration settings."""
    
    openai_api_key: str = Field(..., description="OpenAI API key")
    openai_model: str = Field(default="gpt-4", description="OpenAI model to use")
    default_temperature: float = Field(default=0.2, ge=0.0, le=2.0, description="Default temperature for LLM")
    default_max_tokens: int = Field(default=512, gt=0, description="Default max tokens for LLM")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


class Rapid7Config(BaseSettings):
    """Rapid7 InsightOps configuration (optional)."""
    
    rapid7_api_key: str | None = Field(default=None, description="Rapid7 API key")
    rapid7_region: str = Field(default="us", description="Rapid7 region")
    rapid7_log_set_id: str | None = Field(default=None, description="Rapid7 log set ID")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


class AppConfig(BaseSettings):
    """Application configuration settings."""
    
    app_name: str = Field(default="AI Ops Agent", description="Application name")
    debug: bool = Field(default=False, description="Debug mode")
    log_level: str = Field(default="INFO", description="Logging level")
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


class Settings(BaseSettings):
    """Main settings class that combines all configuration."""
    
    # LLM settings
    openai_api_key: str = Field(..., description="OpenAI API key")
    openai_model: str = Field(default="gpt-4", description="OpenAI model to use")
    default_temperature: float = Field(default=0.2, ge=0.0, le=2.0, description="Default temperature for LLM")
    default_max_tokens: int = Field(default=512, gt=0, description="Default max tokens for LLM")
    
    # Rapid7 settings (optional)
    rapid7_api_key: str | None = Field(default=None, description="Rapid7 API key")
    rapid7_region: str = Field(default="us", description="Rapid7 region")
    rapid7_log_set_id: str | None = Field(default=None, description="Rapid7 log set ID")
    
    # App settings
    app_name: str = Field(default="AI Ops Agent", description="Application name")
    debug: bool = Field(default=False, description="Debug mode")
    log_level: str = Field(default="INFO", description="Logging level")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    @classmethod
    def load(cls) -> "Settings":
        """Load settings from environment and .env file."""
        return cls()


# Global settings instance
settings: Settings | None = None


def get_settings() -> Settings:
    """Get or create the global settings instance."""
    global settings
    if settings is None:
        settings = Settings.load()
    return settings
