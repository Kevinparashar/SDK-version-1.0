# Line-by-line explanation: `ai/py/agno_adapter.py`

## What this file is

- This is a **Python source snapshot** used for documentation inside `sdk_module/`.
- The explanation is generated automatically using heuristics and is intended for onboarding.

## Coverage checklist

- Input handling: parameters, environment variables, external calls (where visible).
- Functionality: what each line contributes to the overall behavior.
- Output: return values and side effects (logging, DB writes, network calls).
- Methods/classes: identified via `class`/`def` lines.
- Libraries/tools: imports and their purpose (high-level).

_Generated: 2025-12-19T18:56:15_

## Line-by-line

| Line | Code | Explanation |
|---:|---|---|
| 1 | `"""` | Docstring start/marker: describes module/class/function intent and usage. |
| 2 | `Agno integration adapter (optional).` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 3 | `` | Blank line used for readability / logical separation. |
| 4 | `Why this file exists:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 5 | `- Management decided "Agno for agents", but environments vary.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 6 | `- This adapter makes Agno optional: if installed, you can wire it in; if not,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 7 | `  SDK still works with the built-in \`ITSMAgent\`.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 8 | `` | Blank line used for readability / logical separation. |
| 9 | `How to use:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 10 | `- Install Agno (once your org confirms the correct package/version).` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 11 | `- Implement the TODOs in \`AgnoAgentAdapter\` to match the Agno APIs you standardize.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 12 | `- Keep \`ITSMAgent\` as the stable SDK-facing interface.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 13 | `"""` | Docstring start/marker: describes module/class/function intent and usage. |
| 14 | `` | Blank line used for readability / logical separation. |
| 15 | `from __future__ import annotations` | Imports a library/module dependency needed by this file. |
| 16 | `` | Blank line used for readability / logical separation. |
| 17 | `from typing import Any, Optional` | Imports a library/module dependency needed by this file. |
| 18 | `` | Blank line used for readability / logical separation. |
| 19 | `from itsm_sdk.foundation.logger import ITSMLogger` | Imports a library/module dependency needed by this file. |
| 20 | `` | Blank line used for readability / logical separation. |
| 21 | `` | Blank line used for readability / logical separation. |
| 22 | `class AgnoNotInstalledError(ImportError):` | Defines class \`AgnoNotInstalledError\`. This introduces a new type with attributes/methods. |
| 23 | `    """Raised when a caller tries to use Agno integration without installing it."""` | Docstring start/marker: describes module/class/function intent and usage. |
| 24 | `` | Blank line used for readability / logical separation. |
| 25 | `` | Blank line used for readability / logical separation. |
| 26 | `def is_agno_available() -> bool:` | Defines function \`is_agno_available(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 27 | `    try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 28 | `        import agno  # type: ignore  # noqa: F401` | Imports a library/module dependency needed by this file. |
| 29 | `        return True` | Returns a value from the current function (output of the function). |
| 30 | `    except Exception:` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 31 | `        return False` | Returns a value from the current function (output of the function). |
| 32 | `` | Blank line used for readability / logical separation. |
| 33 | `` | Blank line used for readability / logical separation. |
| 34 | `class AgnoAgentAdapter:` | Defines class \`AgnoAgentAdapter\`. This introduces a new type with attributes/methods. |
| 35 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 36 | `    Adapter that wraps an Agno agent instance behind a predictable interface.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 37 | `` | Blank line used for readability / logical separation. |
| 38 | `    IMPORTANT:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 39 | `    Agno APIs can differ by version; treat this as a template and pin the version` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 40 | `    once finalized. Then implement the actual wiring (tool registry, memory, etc.).` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 41 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 42 | `` | Blank line used for readability / logical separation. |
| 43 | `    def __init__(self, logger: ITSMLogger, agno_agent: Optional[Any] = None):` | Defines function \`__init__(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 44 | `        if not is_agno_available():` | Conditional branch: executes the block only when the condition is true. |
| 45 | `            raise AgnoNotInstalledError(` | Raises an exception (signals an error/invalid state to the caller). |
| 46 | `                "Agno is not installed. Install it (and pin its version) before using Agno integration."` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 47 | `            )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 48 | `        self.logger = logger` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 49 | `        self.agno_agent = agno_agent` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 50 | `` | Blank line used for readability / logical separation. |
| 51 | `    async def run(self, prompt: str, **kwargs: Any) -> str:` | Defines async function \`run(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 52 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 53 | `        Execute the agent.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 54 | `` | Blank line used for readability / logical separation. |
| 55 | `        This implementation is intentionally version-agnostic:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 56 | `        - If you pass an \`agno_agent\` instance, we try common call patterns:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 57 | `          - async: \`arun(prompt, **kwargs)\`, \`run(prompt, **kwargs)\`` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 58 | `          - sync: \`run(prompt, **kwargs)\` (executed in a thread)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 59 | `          - callable: \`__call__(prompt, **kwargs)\`` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 60 | `        - If the provided agent does not match any known pattern, we raise a clear error.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 61 | `` | Blank line used for readability / logical separation. |
| 62 | `        Once your org pins a specific Agno version, you can tighten this to a single,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 63 | `        explicit call style and add stronger typing.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 64 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 65 | `        if self.agno_agent is None:` | Conditional branch: executes the block only when the condition is true. |
| 66 | `            raise ValueError("AgnoAgentAdapter requires an \`agno_agent\` instance to run.")` | Raises an exception (signals an error/invalid state to the caller). |
| 67 | `` | Blank line used for readability / logical separation. |
| 68 | `        # Prefer async APIs if present` | Comment: developer note; no runtime effect. |
| 69 | `        arun = getattr(self.agno_agent, "arun", None)` | Assignment: stores a computed value into a named variable for later use. |
| 70 | `        if callable(arun):` | Conditional branch: executes the block only when the condition is true. |
| 71 | `            result = await arun(prompt, **kwargs)` | Assignment: stores a computed value into a named variable for later use. |
| 72 | `            return str(result)` | Returns a value from the current function (output of the function). |
| 73 | `` | Blank line used for readability / logical separation. |
| 74 | `        async_run = getattr(self.agno_agent, "run", None)` | Assignment: stores a computed value into a named variable for later use. |
| 75 | `        if callable(async_run):` | Conditional branch: executes the block only when the condition is true. |
| 76 | `            try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 77 | `                result = async_run(prompt, **kwargs)` | Assignment: stores a computed value into a named variable for later use. |
| 78 | `                # If it returned an awaitable, await it` | Comment: developer note; no runtime effect. |
| 79 | `                if hasattr(result, "__await__"):` | Conditional branch: executes the block only when the condition is true. |
| 80 | `                    result = await result` | Assignment: stores a computed value into a named variable for later use. |
| 81 | `                return str(result)` | Returns a value from the current function (output of the function). |
| 82 | `            except TypeError:` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 83 | `                # Signature mismatch, fall through` | Comment: developer note; no runtime effect. |
| 84 | `                pass` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 85 | `` | Blank line used for readability / logical separation. |
| 86 | `        # Callable agent` | Comment: developer note; no runtime effect. |
| 87 | `        if callable(self.agno_agent):` | Conditional branch: executes the block only when the condition is true. |
| 88 | `            result = self.agno_agent(prompt, **kwargs)` | Assignment: stores a computed value into a named variable for later use. |
| 89 | `            if hasattr(result, "__await__"):` | Conditional branch: executes the block only when the condition is true. |
| 90 | `                result = await result` | Assignment: stores a computed value into a named variable for later use. |
| 91 | `            return str(result)` | Returns a value from the current function (output of the function). |
| 92 | `` | Blank line used for readability / logical separation. |
| 93 | `        raise TypeError(` | Raises an exception (signals an error/invalid state to the caller). |
| 94 | `            "Unsupported Agno agent interface. Provide an agent with arun/run or a callable agent object."` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 95 | `        )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 96 | `` | Blank line used for readability / logical separation. |
| 97 | `` | Blank line used for readability / logical separation. |
