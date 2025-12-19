"""
Database connection and session management.
"""

from typing import Optional, Any
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from itsm_sdk.foundation.config import Config
from itsm_sdk.foundation.logger import ITSMLogger
from itsm_sdk.foundation.exceptions import DatabaseError

# Base class for models
Base = declarative_base()


class DatabaseManager:
    """
    Manages database connections and sessions.
    """
    
    def __init__(self, config: Config, logger: ITSMLogger):
        """
        Initialize Database Manager.
        
        Args:
            config: SDK configuration
            logger: Logger instance
        """
        self.config = config
        self.logger = logger
        self.engine: Optional[Any] = None
        self.session_factory: Optional[async_sessionmaker] = None
        self._initialized = False
    
    async def initialize(self) -> None:
        """
        Initialize database connection.
        """
        try:
            self.logger.info("Initializing database connection...")
            
            # Create async engine
            database_url = self.config.get_database_url()
            self.engine = create_async_engine(
                database_url,
                echo=self.config.log_level == "DEBUG",
                pool_pre_ping=True,  # Verify connections before using
                pool_size=5,
                max_overflow=10
            )
            
            # Create session factory
            self.session_factory = async_sessionmaker(
                self.engine,
                class_=AsyncSession,
                expire_on_commit=False
            )
            
            self._initialized = True
            self.logger.info("Database connection initialized")
            
        except Exception as e:
            self.logger.error(f"Database initialization failed: {e}", exc_info=True)
            raise DatabaseError(f"Failed to initialize database: {e}") from e
    
    async def get_session(self) -> AsyncSession:
        """
        Get database session.
        
        Returns:
            AsyncSession instance
            
        Raises:
            DatabaseError: If not initialized
        """
        if not self._initialized:
            raise DatabaseError("Database not initialized. Call initialize() first.")
        
        return self.session_factory()
    
    async def close(self) -> None:
        """Close database connections."""
        if self.engine:
            await self.engine.dispose()
            self.logger.info("Database connections closed")

