# Line-by-line explanation: `domain/py/repository.py`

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
| 2 | `Repository pattern for database operations.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 3 | `"""` | Docstring start/marker: describes module/class/function intent and usage. |
| 4 | `` | Blank line used for readability / logical separation. |
| 5 | `from typing import Optional, List` | Imports a library/module dependency needed by this file. |
| 6 | `from sqlalchemy.ext.asyncio import AsyncSession` | Imports a library/module dependency needed by this file. |
| 7 | `from sqlalchemy import select` | Imports a library/module dependency needed by this file. |
| 8 | `from itsm_sdk.domain.models import Ticket, TicketPriority, TicketCategory` | Imports a library/module dependency needed by this file. |
| 9 | `from itsm_sdk.foundation.logger import ITSMLogger` | Imports a library/module dependency needed by this file. |
| 10 | `from itsm_sdk.foundation.exceptions import DatabaseError` | Imports a library/module dependency needed by this file. |
| 11 | `` | Blank line used for readability / logical separation. |
| 12 | `` | Blank line used for readability / logical separation. |
| 13 | `class TicketRepository:` | Defines class \`TicketRepository\`. This introduces a new type with attributes/methods. |
| 14 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 15 | `    Repository for ticket operations.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 16 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 17 | `    ` | Blank line used for readability / logical separation. |
| 18 | `    def __init__(self, session: AsyncSession, logger: ITSMLogger):` | Defines function \`__init__(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 19 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 20 | `        Initialize repository.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 21 | `        ` | Blank line used for readability / logical separation. |
| 22 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 23 | `            session: Database session` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 24 | `            logger: Logger instance` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 25 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 26 | `        self.session = session` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 27 | `        self.logger = logger` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 28 | `    ` | Blank line used for readability / logical separation. |
| 29 | `    async def create(` | Defines async function \`create(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 30 | `        self,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 31 | `        title: str,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 32 | `        description: str,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 33 | `        priority: TicketPriority = TicketPriority.MEDIUM,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 34 | `        category: TicketCategory = TicketCategory.INCIDENT` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 35 | `    ) -> Ticket:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 36 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 37 | `        Create a new ticket.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 38 | `        ` | Blank line used for readability / logical separation. |
| 39 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 40 | `            title: Ticket title` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 41 | `            description: Ticket description` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 42 | `            priority: Ticket priority` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 43 | `            category: Ticket category` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 44 | `            ` | Blank line used for readability / logical separation. |
| 45 | `        Returns:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 46 | `            Created ticket` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 47 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 48 | `        try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 49 | `            ticket = Ticket(` | Assignment: stores a computed value into a named variable for later use. |
| 50 | `                title=title,` | Assignment: stores a computed value into a named variable for later use. |
| 51 | `                description=description,` | Assignment: stores a computed value into a named variable for later use. |
| 52 | `                priority=priority,` | Assignment: stores a computed value into a named variable for later use. |
| 53 | `                category=category` | Assignment: stores a computed value into a named variable for later use. |
| 54 | `            )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 55 | `            self.session.add(ticket)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 56 | `            await self.session.commit()` | Awaits an async operation; yields control to the event loop until completion. |
| 57 | `            await self.session.refresh(ticket)` | Awaits an async operation; yields control to the event loop until completion. |
| 58 | `            self.logger.info(f"Created ticket: {ticket.id}")` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 59 | `            return ticket` | Returns a value from the current function (output of the function). |
| 60 | `        except Exception as e:` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 61 | `            await self.session.rollback()` | Awaits an async operation; yields control to the event loop until completion. |
| 62 | `            self.logger.error(f"Failed to create ticket: {e}", exc_info=True)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 63 | `            raise DatabaseError(f"Failed to create ticket: {e}") from e` | Raises an exception (signals an error/invalid state to the caller). |
| 64 | `    ` | Blank line used for readability / logical separation. |
| 65 | `    async def get_by_id(self, ticket_id: int) -> Optional[Ticket]:` | Defines async function \`get_by_id(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 66 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 67 | `        Get ticket by ID.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 68 | `        ` | Blank line used for readability / logical separation. |
| 69 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 70 | `            ticket_id: Ticket ID` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 71 | `            ` | Blank line used for readability / logical separation. |
| 72 | `        Returns:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 73 | `            Ticket or None if not found` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 74 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 75 | `        try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 76 | `            result = await self.session.execute(` | Assignment: stores a computed value into a named variable for later use. |
| 77 | `                select(Ticket).where(Ticket.id == ticket_id)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 78 | `            )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 79 | `            return result.scalar_one_or_none()` | Returns a value from the current function (output of the function). |
| 80 | `        except Exception as e:` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 81 | `            self.logger.error(f"Failed to get ticket {ticket_id}: {e}", exc_info=True)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 82 | `            raise DatabaseError(f"Failed to get ticket: {e}") from e` | Raises an exception (signals an error/invalid state to the caller). |
| 83 | `    ` | Blank line used for readability / logical separation. |
| 84 | `    async def get_all(self, limit: int = 100, offset: int = 0) -> List[Ticket]:` | Defines async function \`get_all(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 85 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 86 | `        Get all tickets.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 87 | `        ` | Blank line used for readability / logical separation. |
| 88 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 89 | `            limit: Maximum number of tickets` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 90 | `            offset: Offset for pagination` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 91 | `            ` | Blank line used for readability / logical separation. |
| 92 | `        Returns:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 93 | `            List of tickets` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 94 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 95 | `        try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 96 | `            result = await self.session.execute(` | Assignment: stores a computed value into a named variable for later use. |
| 97 | `                select(Ticket).limit(limit).offset(offset)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 98 | `            )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 99 | `            return list(result.scalars().all())` | Returns a value from the current function (output of the function). |
| 100 | `        except Exception as e:` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 101 | `            self.logger.error(f"Failed to get tickets: {e}", exc_info=True)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 102 | `            raise DatabaseError(f"Failed to get tickets: {e}") from e` | Raises an exception (signals an error/invalid state to the caller). |
| 103 | `    ` | Blank line used for readability / logical separation. |
| 104 | `    async def update(self, ticket: Ticket) -> Ticket:` | Defines async function \`update(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 105 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 106 | `        Update a ticket.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 107 | `        ` | Blank line used for readability / logical separation. |
| 108 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 109 | `            ticket: Ticket to update` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 110 | `            ` | Blank line used for readability / logical separation. |
| 111 | `        Returns:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 112 | `            Updated ticket` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 113 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 114 | `        try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 115 | `            await self.session.commit()` | Awaits an async operation; yields control to the event loop until completion. |
| 116 | `            await self.session.refresh(ticket)` | Awaits an async operation; yields control to the event loop until completion. |
| 117 | `            self.logger.info(f"Updated ticket: {ticket.id}")` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 118 | `            return ticket` | Returns a value from the current function (output of the function). |
| 119 | `        except Exception as e:` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 120 | `            await self.session.rollback()` | Awaits an async operation; yields control to the event loop until completion. |
| 121 | `            self.logger.error(f"Failed to update ticket: {e}", exc_info=True)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 122 | `            raise DatabaseError(f"Failed to update ticket: {e}") from e` | Raises an exception (signals an error/invalid state to the caller). |
| 123 | `    ` | Blank line used for readability / logical separation. |
| 124 | `    async def delete(self, ticket_id: int) -> bool:` | Defines async function \`delete(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 125 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 126 | `        Delete a ticket.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 127 | `        ` | Blank line used for readability / logical separation. |
| 128 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 129 | `            ticket_id: Ticket ID` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 130 | `            ` | Blank line used for readability / logical separation. |
| 131 | `        Returns:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 132 | `            True if deleted, False if not found` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 133 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 134 | `        try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 135 | `            ticket = await self.get_by_id(ticket_id)` | Assignment: stores a computed value into a named variable for later use. |
| 136 | `            if ticket:` | Conditional branch: executes the block only when the condition is true. |
| 137 | `                await self.session.delete(ticket)` | Awaits an async operation; yields control to the event loop until completion. |
| 138 | `                await self.session.commit()` | Awaits an async operation; yields control to the event loop until completion. |
| 139 | `                self.logger.info(f"Deleted ticket: {ticket_id}")` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 140 | `                return True` | Returns a value from the current function (output of the function). |
| 141 | `            return False` | Returns a value from the current function (output of the function). |
| 142 | `        except Exception as e:` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 143 | `            await self.session.rollback()` | Awaits an async operation; yields control to the event loop until completion. |
| 144 | `            self.logger.error(f"Failed to delete ticket: {e}", exc_info=True)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 145 | `            raise DatabaseError(f"Failed to delete ticket: {e}") from e` | Raises an exception (signals an error/invalid state to the caller). |
| 146 | `` | Blank line used for readability / logical separation. |
