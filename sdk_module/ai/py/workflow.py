"""
Workflow orchestration using LangChain.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Dict, Any, Mapping

try:
    # LangChain v0.1+ (PromptTemplate is still available through this path)
    from langchain.prompts import PromptTemplate  # type: ignore
except Exception:  # pragma: no cover
    PromptTemplate = None  # type: ignore

from itsm_sdk.foundation.config import Config
from itsm_sdk.foundation.logger import ITSMLogger
from itsm_sdk.ai.gateway import AIGateway


@dataclass(frozen=True)
class TemplateWorkflow:
    """
    A minimal, production-friendly workflow primitive:
    - deterministic prompt formatting
    - optional input validation by variable names
    - uses the SDK's AIGateway (LiteLLM) for execution
    """

    name: str
    template: str
    input_variables: tuple[str, ...]
    description: str = ""


class WorkflowManager:
    """
    Manages workflows using LangChain primitives (PromptTemplate) + SDK gateway.

    Why this design:
    - You get LangChain prompt templating without forcing an OpenAI-only runtime.
    - Your actual LLM call path stays centralized in `AIGateway` (LiteLLM),
      which is what you want for enterprise gateway control.
    """
    
    def __init__(self, config: Config, logger: ITSMLogger, ai_gateway: AIGateway):
        """
        Initialize Workflow Manager.
        
        Args:
            config: SDK configuration
            logger: Logger instance
            ai_gateway: AI Gateway instance
        """
        self.config = config
        self.logger = logger
        self.ai_gateway = ai_gateway
        self._workflows: dict[str, TemplateWorkflow] = {}
        self._langchain_available = PromptTemplate is not None
        if not self._langchain_available:
            self.logger.warning(
                "LangChain is not available; workflow templating will run in basic mode. "
                "Install with: pip install langchain"
            )
    
    def register_template_workflow(
        self,
        name: str,
        template: str,
        input_variables: tuple[str, ...],
        description: str = "",
    ) -> None:
        """
        Register a workflow defined purely by a prompt template.

        This is the recommended starter pattern for an SDK:
        - stable API surface
        - easy to test (prompt in → text out)
        - easy to evolve (new template versions, new workflows)
        """

        self._workflows[name] = TemplateWorkflow(
            name=name,
            template=template,
            input_variables=input_variables,
            description=description,
        )
    
    async def run_workflow(
        self,
        workflow_name: str,
        input_data: Dict[str, Any],
        template: Optional[str] = None
    ) -> str:
        """
        Run a workflow.
        
        Args:
            workflow_name: Name of the workflow
            input_data: Input data for workflow
            template: Prompt template (optional)
            
        Returns:
            Workflow result
        """
        try:
            self.logger.info(f"Running workflow: {workflow_name}")

            # Priority:
            # 1) Explicit template passed to this call
            # 2) Registered template workflow
            # 3) Fallback basic prompt
            if template is not None:
                prompt_text = template.format(**input_data)
            elif workflow_name in self._workflows:
                wf = self._workflows[workflow_name]
                missing = [k for k in wf.input_variables if k not in input_data]
                if missing:
                    raise ValueError(f"Missing required workflow inputs: {missing}")

                if self._langchain_available:
                    prompt_text = PromptTemplate(
                        template=wf.template,
                        input_variables=list(wf.input_variables),
                    ).format(**input_data)
                else:
                    prompt_text = wf.template.format(**input_data)
            else:
                prompt_text = f"Process the following data: {input_data}"

            result = await self.ai_gateway.generate(prompt_text)
            self.logger.info(f"Workflow {workflow_name} completed")
            return result
            
        except Exception as e:
            self.logger.error(f"Workflow {workflow_name} failed: {e}", exc_info=True)
            raise

