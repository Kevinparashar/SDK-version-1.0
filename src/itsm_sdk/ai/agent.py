"""
AI Agent implementation for ITSM workflows.
"""

from typing import Optional, Dict, Any
from itsm_sdk.foundation.config import Config
from itsm_sdk.foundation.logger import ITSMLogger
from itsm_sdk.ai.gateway import AIGateway
from itsm_sdk.ai.workflow import WorkflowManager


class ITSMAgent:
    """
    AI Agent for ITSM operations.
    Handles ticket triage, classification, and responses.
    """
    
    def __init__(
        self,
        config: Config,
        logger: ITSMLogger,
        ai_gateway: AIGateway,
        workflow_manager: WorkflowManager
    ):
        """
        Initialize ITSM Agent.
        
        Args:
            config: SDK configuration
            logger: Logger instance
            ai_gateway: AI Gateway instance
            workflow_manager: Workflow Manager instance
        """
        self.config = config
        self.logger = logger
        self.ai_gateway = ai_gateway
        self.workflow_manager = workflow_manager
    
    async def triage_ticket(
        self,
        ticket_description: str,
        ticket_metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Triage a ticket using AI.
        
        Args:
            ticket_description: Ticket description
            ticket_metadata: Additional ticket metadata
            
        Returns:
            Triage result with priority, category, etc.
        """
        try:
            self.logger.info("Triaging ticket with AI")
            
            prompt = f"""
            Analyze the following ITSM ticket and provide:
            1. Priority (Low, Medium, High, Critical)
            2. Category (Incident, Request, Problem, Change)
            3. Suggested assignment group
            4. Estimated resolution time
            
            Ticket Description: {ticket_description}
            """
            
            if ticket_metadata:
                prompt += f"\nMetadata: {ticket_metadata}"
            
            result = await self.ai_gateway.generate(prompt, temperature=0.3)
            
            # Parse result (simplified - in production, use structured output)
            triage_result = {
                "priority": "Medium",  # Would be parsed from AI response
                "category": "Incident",
                "suggested_group": "IT Support",
                "estimated_time": "2 hours",
                "ai_reasoning": result
            }
            
            self.logger.info("Ticket triage completed")
            return triage_result
            
        except Exception as e:
            self.logger.error(f"Ticket triage failed: {e}", exc_info=True)
            raise
    
    async def generate_response(
        self,
        ticket: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Generate AI response for a ticket.
        
        Args:
            ticket: Ticket information
            context: Additional context
            
        Returns:
            Generated response text
        """
        try:
            self.logger.info("Generating AI response")
            
            prompt = f"""
            Generate a professional ITSM response for the following ticket:
            
            Ticket: {ticket.get('title', 'N/A')}
            Description: {ticket.get('description', 'N/A')}
            """
            
            if context:
                prompt += f"\nContext: {context}"
            
            response = await self.ai_gateway.generate(prompt, temperature=0.7)
            
            self.logger.info("Response generated")
            return response
            
        except Exception as e:
            self.logger.error(f"Response generation failed: {e}", exc_info=True)
            raise

