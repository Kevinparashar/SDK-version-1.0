"""
AI Gateway using LiteLLM for multi-provider LLM access.
"""

import asyncio
from typing import Optional, Dict, Any, List
from itsm_sdk.foundation.config import Config
from itsm_sdk.foundation.logger import ITSMLogger
from itsm_sdk.foundation.exceptions import AIError

try:
    from litellm import completion
    LITELLM_AVAILABLE = True
except ImportError:
    LITELLM_AVAILABLE = False
    completion = None


class AIGateway:
    """
    AI Gateway wrapper using LiteLLM.
    Provides unified interface to multiple LLM providers.
    """
    
    def __init__(self, config: Config, logger: ITSMLogger):
        """
        Initialize AI Gateway.
        
        Args:
            config: SDK configuration
            logger: Logger instance
        """
        if not LITELLM_AVAILABLE:
            raise ImportError("LiteLLM is not installed. Install it with: pip install litellm")
        
        self.config = config
        self.logger = logger
        self.api_key = config.litellm_api_key
        self.model = config.litellm_model
        
        if not self.api_key:
            self.logger.warning("LiteLLM API key not set. Some features may not work.")
    
    async def generate(
        self,
        prompt: str,
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000,
        **kwargs
    ) -> str:
        """
        Generate text using LLM.
        
        Args:
            prompt: Input prompt
            model: Model name (overrides config)
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum tokens to generate
            **kwargs: Additional parameters
            
        Returns:
            Generated text
            
        Raises:
            AIError: If generation fails
        """
        try:
            self.logger.debug(f"Generating with model: {model or self.model}")

            # `litellm.completion()` is synchronous; run it off the event loop so
            # SDK users can safely use `await` without blocking.
            response = await asyncio.to_thread(
                completion,
                model=model or self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
                api_key=self.api_key,
                **kwargs,
            )
            
            # Extract text from response
            if hasattr(response, 'choices') and len(response.choices) > 0:
                generated_text = response.choices[0].message.content
                self.logger.debug(f"Generated {len(generated_text)} characters")
                return generated_text
            else:
                raise AIError("No response from LLM")
                
        except Exception as e:
            self.logger.error(f"AI generation failed: {e}", exc_info=True)
            raise AIError(f"Failed to generate text: {e}") from e
    
    async def generate_batch(
        self,
        prompts: List[str],
        model: Optional[str] = None,
        **kwargs
    ) -> List[str]:
        """
        Generate text for multiple prompts.
        
        Args:
            prompts: List of input prompts
            model: Model name
            **kwargs: Additional parameters
            
        Returns:
            List of generated texts
        """
        results = []
        for prompt in prompts:
            result = await self.generate(prompt, model=model, **kwargs)
            results.append(result)
        return results

