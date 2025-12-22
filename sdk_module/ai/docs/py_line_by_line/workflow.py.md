# Line-by-line explanation: `ai/py/workflow.py`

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
| 2 | `Workflow orchestration using LangChain.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 3 | `"""` | Docstring start/marker: describes module/class/function intent and usage. |
| 4 | `` | Blank line used for readability / logical separation. |
| 5 | `from __future__ import annotations` | Imports a library/module dependency needed by this file. |
| 6 | `` | Blank line used for readability / logical separation. |
| 7 | `from dataclasses import dataclass` | Imports a library/module dependency needed by this file. |
| 8 | `from typing import Optional, Dict, Any, Mapping` | Imports a library/module dependency needed by this file. |
| 9 | `` | Blank line used for readability / logical separation. |
| 10 | `try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 11 | `    # LangChain v0.1+ (PromptTemplate is still available through this path)` | Comment: developer note; no runtime effect. |
| 12 | `    from langchain.prompts import PromptTemplate  # type: ignore` | Imports a library/module dependency needed by this file. |
| 13 | `except Exception:  # pragma: no cover` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 14 | `    PromptTemplate = None  # type: ignore` | Assignment: stores a computed value into a named variable for later use. |
| 15 | `` | Blank line used for readability / logical separation. |
| 16 | `from itsm_sdk.foundation.config import Config` | Imports a library/module dependency needed by this file. |
| 17 | `from itsm_sdk.foundation.logger import ITSMLogger` | Imports a library/module dependency needed by this file. |
| 18 | `from itsm_sdk.ai.gateway import AIGateway` | Imports a library/module dependency needed by this file. |
| 19 | `` | Blank line used for readability / logical separation. |
| 20 | `` | Blank line used for readability / logical separation. |
| 21 | `@dataclass(frozen=True)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 22 | `class TemplateWorkflow:` | Defines class \`TemplateWorkflow\`. This introduces a new type with attributes/methods. |
| 23 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 24 | `    A minimal, production-friendly workflow primitive:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 25 | `    - deterministic prompt formatting` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 26 | `    - optional input validation by variable names` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 27 | `    - uses the SDK's AIGateway (LiteLLM) for execution` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 28 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 29 | `` | Blank line used for readability / logical separation. |
| 30 | `    name: str` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 31 | `    template: str` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 32 | `    input_variables: tuple[str, ...]` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 33 | `    description: str = ""` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 34 | `` | Blank line used for readability / logical separation. |
| 35 | `` | Blank line used for readability / logical separation. |
| 36 | `class WorkflowManager:` | Defines class \`WorkflowManager\`. This introduces a new type with attributes/methods. |
| 37 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 38 | `    Manages workflows using LangChain primitives (PromptTemplate) + SDK gateway.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 39 | `` | Blank line used for readability / logical separation. |
| 40 | `    Why this design:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 41 | `    - You get LangChain prompt templating without forcing an OpenAI-only runtime.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 42 | `    - Your actual LLM call path stays centralized in \`AIGateway\` (LiteLLM),` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 43 | `      which is what you want for enterprise gateway control.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 44 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 45 | `    ` | Blank line used for readability / logical separation. |
| 46 | `    def __init__(self, config: Config, logger: ITSMLogger, ai_gateway: AIGateway):` | Defines function \`__init__(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 47 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 48 | `        Initialize Workflow Manager.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 49 | `        ` | Blank line used for readability / logical separation. |
| 50 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 51 | `            config: SDK configuration` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 52 | `            logger: Logger instance` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 53 | `            ai_gateway: AI Gateway instance` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 54 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 55 | `        self.config = config` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 56 | `        self.logger = logger` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 57 | `        self.ai_gateway = ai_gateway` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 58 | `        self._workflows: dict[str, TemplateWorkflow] = {}` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 59 | `        self._langchain_available = PromptTemplate is not None` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 60 | `        if not self._langchain_available:` | Conditional branch: executes the block only when the condition is true. |
| 61 | `            self.logger.warning(` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 62 | `                "LangChain is not available; workflow templating will run in basic mode. "` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 63 | `                "Install with: pip install langchain"` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 64 | `            )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 65 | `    ` | Blank line used for readability / logical separation. |
| 66 | `    def register_template_workflow(` | Defines function \`register_template_workflow(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 67 | `        self,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 68 | `        name: str,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 69 | `        template: str,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 70 | `        input_variables: tuple[str, ...],` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 71 | `        description: str = "",` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 72 | `    ) -> None:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 73 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 74 | `        Register a workflow defined purely by a prompt template.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 75 | `` | Blank line used for readability / logical separation. |
| 76 | `        This is the recommended starter pattern for an SDK:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 77 | `        - stable API surface` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 78 | `        - easy to test (prompt in → text out)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 79 | `        - easy to evolve (new template versions, new workflows)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 80 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 81 | `` | Blank line used for readability / logical separation. |
| 82 | `        self._workflows[name] = TemplateWorkflow(` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 83 | `            name=name,` | Assignment: stores a computed value into a named variable for later use. |
| 84 | `            template=template,` | Assignment: stores a computed value into a named variable for later use. |
| 85 | `            input_variables=input_variables,` | Assignment: stores a computed value into a named variable for later use. |
| 86 | `            description=description,` | Assignment: stores a computed value into a named variable for later use. |
| 87 | `        )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 88 | `    ` | Blank line used for readability / logical separation. |
| 89 | `    async def run_workflow(` | Defines async function \`run_workflow(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 90 | `        self,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 91 | `        workflow_name: str,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 92 | `        input_data: Dict[str, Any],` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 93 | `        template: Optional[str] = None` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 94 | `    ) -> str:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 95 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 96 | `        Run a workflow.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 97 | `        ` | Blank line used for readability / logical separation. |
| 98 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 99 | `            workflow_name: Name of the workflow` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 100 | `            input_data: Input data for workflow` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 101 | `            template: Prompt template (optional)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 102 | `            ` | Blank line used for readability / logical separation. |
| 103 | `        Returns:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 104 | `            Workflow result` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 105 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 106 | `        try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 107 | `            self.logger.info(f"Running workflow: {workflow_name}")` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 108 | `` | Blank line used for readability / logical separation. |
| 109 | `            # Priority:` | Comment: developer note; no runtime effect. |
| 110 | `            # 1) Explicit template passed to this call` | Comment: developer note; no runtime effect. |
| 111 | `            # 2) Registered template workflow` | Comment: developer note; no runtime effect. |
| 112 | `            # 3) Fallback basic prompt` | Comment: developer note; no runtime effect. |
| 113 | `            if template is not None:` | Conditional branch: executes the block only when the condition is true. |
| 114 | `                prompt_text = template.format(**input_data)` | Assignment: stores a computed value into a named variable for later use. |
| 115 | `            elif workflow_name in self._workflows:` | Additional conditional branch checked when prior \`if/elif\` conditions were false. |
| 116 | `                wf = self._workflows[workflow_name]` | Assignment: stores a computed value into a named variable for later use. |
| 117 | `                missing = [k for k in wf.input_variables if k not in input_data]` | Assignment: stores a computed value into a named variable for later use. |
| 118 | `                if missing:` | Conditional branch: executes the block only when the condition is true. |
| 119 | `                    raise ValueError(f"Missing required workflow inputs: {missing}")` | Raises an exception (signals an error/invalid state to the caller). |
| 120 | `` | Blank line used for readability / logical separation. |
| 121 | `                if self._langchain_available:` | Conditional branch: executes the block only when the condition is true. |
| 122 | `                    prompt_text = PromptTemplate(` | Assignment: stores a computed value into a named variable for later use. |
| 123 | `                        template=wf.template,` | Assignment: stores a computed value into a named variable for later use. |
| 124 | `                        input_variables=list(wf.input_variables),` | Assignment: stores a computed value into a named variable for later use. |
| 125 | `                    ).format(**input_data)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 126 | `                else:` | Fallback branch when all prior \`if/elif\` conditions were false. |
| 127 | `                    prompt_text = wf.template.format(**input_data)` | Assignment: stores a computed value into a named variable for later use. |
| 128 | `            else:` | Fallback branch when all prior \`if/elif\` conditions were false. |
| 129 | `                prompt_text = f"Process the following data: {input_data}"` | Assignment: stores a computed value into a named variable for later use. |
| 130 | `` | Blank line used for readability / logical separation. |
| 131 | `            result = await self.ai_gateway.generate(prompt_text)` | Assignment: stores a computed value into a named variable for later use. |
| 132 | `            self.logger.info(f"Workflow {workflow_name} completed")` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 133 | `            return result` | Returns a value from the current function (output of the function). |
| 134 | `            ` | Blank line used for readability / logical separation. |
| 135 | `        except Exception as e:` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 136 | `            self.logger.error(f"Workflow {workflow_name} failed: {e}", exc_info=True)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 137 | `            raise` | Raises an exception (signals an error/invalid state to the caller). |
| 138 | `` | Blank line used for readability / logical separation. |
