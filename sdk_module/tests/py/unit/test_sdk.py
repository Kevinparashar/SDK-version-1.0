"""
Unit tests for SDK core components.
"""

import pytest
from itsm_sdk.foundation.config import Config
from itsm_sdk.foundation.sdk import ITSMSDK
from itsm_sdk.foundation.exceptions import ConfigurationError


class TestConfig:
    """Test configuration management."""
    
    def test_config_from_env(self):
        """Test creating config from environment."""
        config = Config.from_env()
        assert config is not None
        assert config.db_host == "localhost" or config.db_host  # Default or env value
    
    def test_get_database_url(self):
        """Test database URL generation."""
        config = Config.from_env()
        url = config.get_database_url()
        assert "postgresql" in url
        assert config.db_name in url


class TestSDK:
    """Test main SDK class."""
    
    @pytest.mark.asyncio
    async def test_sdk_initialization(self):
        """Test SDK initialization."""
        config = Config.from_env()
        sdk = ITSMSDK(config)
        
        assert not sdk.is_initialized
        await sdk.initialize()
        assert sdk.is_initialized
        assert sdk.logger is not None
        
        await sdk.close()
    
    def test_sdk_without_config(self):
        """Test SDK with None config raises error."""
        with pytest.raises(ConfigurationError):
            ITSMSDK(None)

