"""
Integration tests for database operations.
"""

import pytest
from itsm_sdk.foundation.config import Config
from itsm_sdk.foundation.logger import ITSMLogger
from itsm_sdk.infra.database import DatabaseManager
from itsm_sdk.domain.models import Ticket, TicketPriority, TicketCategory
from itsm_sdk.domain.repository import TicketRepository


@pytest.mark.asyncio
async def test_database_connection():
    """Test database connection."""
    config = Config.from_env()
    logger = ITSMLogger(config)
    db_manager = DatabaseManager(config, logger)
    
    await db_manager.initialize()
    assert db_manager._initialized
    
    session = await db_manager.get_session()
    assert session is not None
    
    await db_manager.close()


@pytest.mark.asyncio
@pytest.mark.skip(reason="Requires database setup")
async def test_ticket_crud():
    """Test ticket CRUD operations."""
    config = Config.from_env()
    logger = ITSMLogger(config)
    db_manager = DatabaseManager(config, logger)
    
    await db_manager.initialize()
    session = await db_manager.get_session()
    
    repo = TicketRepository(session, logger)
    
    # Create
    ticket = await repo.create(
        title="Test Ticket",
        description="Test Description",
        priority=TicketPriority.HIGH,
        category=TicketCategory.INCIDENT
    )
    assert ticket.id is not None
    assert ticket.title == "Test Ticket"
    
    # Read
    retrieved = await repo.get_by_id(ticket.id)
    assert retrieved is not None
    assert retrieved.title == "Test Ticket"
    
    # Update
    retrieved.title = "Updated Title"
    updated = await repo.update(retrieved)
    assert updated.title == "Updated Title"
    
    # Delete
    deleted = await repo.delete(ticket.id)
    assert deleted is True
    
    await db_manager.close()

