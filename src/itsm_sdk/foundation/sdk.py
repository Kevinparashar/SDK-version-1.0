"""
Main SDK entry point and initialization.
"""

from typing import Optional
from itsm_sdk.foundation.config import Config
from itsm_sdk.foundation.logger import ITSMLogger
from itsm_sdk.foundation.exceptions import ConfigurationError


class ITSMSDK:
    """
    Main SDK class - entry point for all SDK operations.
    
    Example:
        ```python
        from itsm_sdk import ITSMSDK
        from itsm_sdk.foundation.config import Config
        
        # Initialize SDK
        config = Config.from_env()
        sdk = ITSMSDK(config)
        await sdk.initialize()
        
        # Use SDK components
        # ...
        
        # Cleanup
        await sdk.close()
        ```
    """
    
    def __init__(self, config: Config):
        """
        Initialize SDK with configuration.
        
        Args:
            config: SDK configuration object
            
        Raises:
            ConfigurationError: If configuration is invalid
        """
        if not config:
            raise ConfigurationError("Config cannot be None")
        
        self.config = config
        self.logger: Optional[ITSMLogger] = None
        self._initialized = False
    
    async def initialize(self) -> None:
        """
        Initialize SDK components.
        Must be called before using SDK.
        """
        if self._initialized:
            if self.logger:
                self.logger.warning("SDK already initialized")
            return
        
        # Initialize logger
        self.logger = ITSMLogger(self.config)
        self.logger.info("Initializing ITSMSDK...")
        
        # Initialize database connection (lazy loading)
        # Will be initialized when first accessed
        
        # Initialize AI components (lazy loading)
        # Will be initialized when first accessed
        
        self._initialized = True
        self.logger.info("ITSMSDK initialized successfully")
    
    async def close(self) -> None:
        """
        Cleanup SDK resources.
        Should be called when done using SDK.
        """
        if self.logger:
            self.logger.info("Closing ITSMSDK")
        
        # Close database connections
        # Close AI connections
        
        self._initialized = False
        if self.logger:
            self.logger.info("ITSMSDK closed")
    
    @property
    def is_initialized(self) -> bool:
        """Check if SDK is initialized."""
        return self._initialized
