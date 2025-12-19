"""
Repository pattern for database operations.
"""

from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from itsm_sdk.domain.models import Ticket, TicketPriority, TicketCategory
from itsm_sdk.foundation.logger import ITSMLogger
from itsm_sdk.foundation.exceptions import DatabaseError


class TicketRepository:
    """
    Repository for ticket operations.
    """
    
    def __init__(self, session: AsyncSession, logger: ITSMLogger):
        """
        Initialize repository.
        
        Args:
            session: Database session
            logger: Logger instance
        """
        self.session = session
        self.logger = logger
    
    async def create(
        self,
        title: str,
        description: str,
        priority: TicketPriority = TicketPriority.MEDIUM,
        category: TicketCategory = TicketCategory.INCIDENT
    ) -> Ticket:
        """
        Create a new ticket.
        
        Args:
            title: Ticket title
            description: Ticket description
            priority: Ticket priority
            category: Ticket category
            
        Returns:
            Created ticket
        """
        try:
            ticket = Ticket(
                title=title,
                description=description,
                priority=priority,
                category=category
            )
            self.session.add(ticket)
            await self.session.commit()
            await self.session.refresh(ticket)
            self.logger.info(f"Created ticket: {ticket.id}")
            return ticket
        except Exception as e:
            await self.session.rollback()
            self.logger.error(f"Failed to create ticket: {e}", exc_info=True)
            raise DatabaseError(f"Failed to create ticket: {e}") from e
    
    async def get_by_id(self, ticket_id: int) -> Optional[Ticket]:
        """
        Get ticket by ID.
        
        Args:
            ticket_id: Ticket ID
            
        Returns:
            Ticket or None if not found
        """
        try:
            result = await self.session.execute(
                select(Ticket).where(Ticket.id == ticket_id)
            )
            return result.scalar_one_or_none()
        except Exception as e:
            self.logger.error(f"Failed to get ticket {ticket_id}: {e}", exc_info=True)
            raise DatabaseError(f"Failed to get ticket: {e}") from e
    
    async def get_all(self, limit: int = 100, offset: int = 0) -> List[Ticket]:
        """
        Get all tickets.
        
        Args:
            limit: Maximum number of tickets
            offset: Offset for pagination
            
        Returns:
            List of tickets
        """
        try:
            result = await self.session.execute(
                select(Ticket).limit(limit).offset(offset)
            )
            return list(result.scalars().all())
        except Exception as e:
            self.logger.error(f"Failed to get tickets: {e}", exc_info=True)
            raise DatabaseError(f"Failed to get tickets: {e}") from e
    
    async def update(self, ticket: Ticket) -> Ticket:
        """
        Update a ticket.
        
        Args:
            ticket: Ticket to update
            
        Returns:
            Updated ticket
        """
        try:
            await self.session.commit()
            await self.session.refresh(ticket)
            self.logger.info(f"Updated ticket: {ticket.id}")
            return ticket
        except Exception as e:
            await self.session.rollback()
            self.logger.error(f"Failed to update ticket: {e}", exc_info=True)
            raise DatabaseError(f"Failed to update ticket: {e}") from e
    
    async def delete(self, ticket_id: int) -> bool:
        """
        Delete a ticket.
        
        Args:
            ticket_id: Ticket ID
            
        Returns:
            True if deleted, False if not found
        """
        try:
            ticket = await self.get_by_id(ticket_id)
            if ticket:
                await self.session.delete(ticket)
                await self.session.commit()
                self.logger.info(f"Deleted ticket: {ticket_id}")
                return True
            return False
        except Exception as e:
            await self.session.rollback()
            self.logger.error(f"Failed to delete ticket: {e}", exc_info=True)
            raise DatabaseError(f"Failed to delete ticket: {e}") from e

