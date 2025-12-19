"""
Basic usage example of ITSM SDK.
"""

import asyncio
from itsm_sdk import ITSMSDK
from itsm_sdk.foundation.config import Config


async def main():
    """Main function demonstrating SDK usage."""
    # Initialize SDK
    config = Config.from_env()
    sdk = ITSMSDK(config)
    
    try:
        # Initialize SDK
        await sdk.initialize()
        print("SDK initialized successfully!")
        
        # Your SDK operations here
        # Example: Create ticket, use AI agent, etc.
        
    finally:
        # Always close SDK
        await sdk.close()
        print("SDK closed")


if __name__ == "__main__":
    asyncio.run(main())

