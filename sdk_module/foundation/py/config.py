"""
Configuration management for ITSM SDK.
Uses environment variables and .env file for settings.
"""

from typing import Optional

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Load .env file if it exists
load_dotenv()


class Config(BaseSettings):
    """
    SDK Configuration class.
    Reads from environment variables or .env file.
    """
    
    # Pydantic v2 settings configuration (replaces inner class Config)
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # Database Configuration
    db_host: str = Field(default="localhost")
    db_port: int = Field(default=5432)
    db_name: str = Field(default="itsm_sdk_db")
    db_user: str = Field(default="postgres")
    db_password: str = Field(default="")
    
    # AI Gateway Configuration (LiteLLM)
    litellm_api_key: Optional[str] = Field(default=None)
    litellm_model: str = Field(default="gpt-3.5-turbo")
    
    # LangChain Configuration
    langchain_verbose: bool = Field(default=False)
    
    # Logging Configuration
    log_level: str = Field(default="INFO")
    log_file: Optional[str] = Field(default=None)
    
    @classmethod
    def from_env(cls) -> "Config":
        """
        Create Config instance from environment variables.
        
        Returns:
            Config instance
        """
        return cls()
    
    def get_database_url(self) -> str:
        """
        Get PostgreSQL connection URL.
        
        Returns:
            Database connection string
        """
        return f"postgresql+asyncpg://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"

