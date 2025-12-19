"""
Custom exceptions for ITSM SDK.
"""


class ITSMSDKError(Exception):
    """Base exception for ITSM SDK."""
    pass


class ConfigurationError(ITSMSDKError):
    """Raised when configuration is invalid."""
    pass


class DatabaseError(ITSMSDKError):
    """Raised when database operation fails."""
    pass


class AIError(ITSMSDKError):
    """Raised when AI operation fails."""
    pass


class ValidationError(ITSMSDKError):
    """Raised when data validation fails."""
    pass

