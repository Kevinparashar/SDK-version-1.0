"""
Configuration management for ITSM SDK.
Uses environment variables and .env file for settings.
"""

from typing import Optional
try:
    from pydantic_settings import BaseSettings
except ImportError:
    # Fallback for older pydantic versions
    from pydantic import BaseSettings
from pydantic import Field
from dotenv import load_dotenv

# Load .env file if it exists
load_dotenv()


class Config(BaseSettings):
    """
    SDK Configuration class.
    Reads from environment variables or .env file.
    """
    
    # Database Configuration
    db_host: str = Field(default="localhost", env="DB_HOST")
    db_port: int = Field(default=5432, env="DB_PORT")
    db_name: str = Field(default="itsm_sdk_db", env="DB_NAME")
    db_user: str = Field(default="postgres", env="DB_USER")
    db_password: str = Field(default="", env="DB_PASSWORD")
    
    # AI Gateway Configuration (LiteLLM)
    litellm_api_key: Optional[str] = Field(default=None, env="LITELLM_API_KEY")
    litellm_model: str = Field(default="gpt-3.5-turbo", env="LITELLM_MODEL")
    
    # LangChain Configuration
    langchain_verbose: bool = Field(default=False, env="LANGCHAIN_VERBOSE")
    
    # Logging Configuration
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    log_file: Optional[str] = Field(default=None, env="LOG_FILE")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
    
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

