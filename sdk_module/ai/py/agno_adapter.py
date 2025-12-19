"""
Agno integration adapter (optional).

Why this file exists:
- Management decided "Agno for agents", but environments vary.
- This adapter makes Agno optional: if installed, you can wire it in; if not,
  SDK still works with the built-in `ITSMAgent`.

How to use:
- Install Agno (once your org confirms the correct package/version).
- Implement the TODOs in `AgnoAgentAdapter` to match the Agno APIs you standardize.
- Keep `ITSMAgent` as the stable SDK-facing interface.
"""

from __future__ import annotations

from typing import Any, Optional

from itsm_sdk.foundation.logger import ITSMLogger


class AgnoNotInstalledError(ImportError):
    """Raised when a caller tries to use Agno integration without installing it."""


def is_agno_available() -> bool:
    try:
        import agno  # type: ignore  # noqa: F401
        return True
    except Exception:
        return False


class AgnoAgentAdapter:
    """
    Adapter that wraps an Agno agent instance behind a predictable interface.

    IMPORTANT:
    Agno APIs can differ by version; treat this as a template and pin the version
    once finalized. Then implement the actual wiring (tool registry, memory, etc.).
    """

    def __init__(self, logger: ITSMLogger, agno_agent: Optional[Any] = None):
        if not is_agno_available():
            raise AgnoNotInstalledError(
                "Agno is not installed. Install it (and pin its version) before using Agno integration."
            )
        self.logger = logger
        self.agno_agent = agno_agent

    async def run(self, prompt: str, **kwargs: Any) -> str:
        """
        Execute the agent.

        This implementation is intentionally version-agnostic:
        - If you pass an `agno_agent` instance, we try common call patterns:
          - async: `arun(prompt, **kwargs)`, `run(prompt, **kwargs)`
          - sync: `run(prompt, **kwargs)` (executed in a thread)
          - callable: `__call__(prompt, **kwargs)`
        - If the provided agent does not match any known pattern, we raise a clear error.

        Once your org pins a specific Agno version, you can tighten this to a single,
        explicit call style and add stronger typing.
        """
        if self.agno_agent is None:
            raise ValueError("AgnoAgentAdapter requires an `agno_agent` instance to run.")

        # Prefer async APIs if present
        arun = getattr(self.agno_agent, "arun", None)
        if callable(arun):
            result = await arun(prompt, **kwargs)
            return str(result)

        async_run = getattr(self.agno_agent, "run", None)
        if callable(async_run):
            try:
                result = async_run(prompt, **kwargs)
                # If it returned an awaitable, await it
                if hasattr(result, "__await__"):
                    result = await result
                return str(result)
            except TypeError:
                # Signature mismatch, fall through
                pass

        # Callable agent
        if callable(self.agno_agent):
            result = self.agno_agent(prompt, **kwargs)
            if hasattr(result, "__await__"):
                result = await result
            return str(result)

        raise TypeError(
            "Unsupported Agno agent interface. Provide an agent with arun/run or a callable agent object."
        )


