# Line-by-line explanation: `infra/py/database.py`

## What this file is

- This is a **Python source snapshot** used for documentation inside `sdk_module/`.
- The explanation is generated automatically using heuristics and is intended for onboarding.

## Coverage checklist

- Input handling: parameters, environment variables, external calls (where visible).
- Functionality: what each line contributes to the overall behavior.
- Output: return values and side effects (logging, DB writes, network calls).
- Methods/classes: identified via `class`/`def` lines.
- Libraries/tools: imports and their purpose (high-level).

_Generated: 2025-12-19T16:50:58_

## Line-by-line

| Line | Code | Explanation |
|---:|---|---|
| 1 | `"""` | Docstring start/marker: describes module/class/function intent and usage. |
| 2 | `Database connection and session management.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 3 | `"""` | Docstring start/marker: describes module/class/function intent and usage. |
| 4 | `` | Blank line used for readability / logical separation. |
| 5 | `from typing import Optional, Any` | Imports a library/module dependency needed by this file. |
| 6 | `from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker` | Imports a library/module dependency needed by this file. |
| 7 | `from sqlalchemy.orm import declarative_base` | Imports a library/module dependency needed by this file. |
| 8 | `from itsm_sdk.foundation.config import Config` | Imports a library/module dependency needed by this file. |
| 9 | `from itsm_sdk.foundation.logger import ITSMLogger` | Imports a library/module dependency needed by this file. |
| 10 | `from itsm_sdk.foundation.exceptions import DatabaseError` | Imports a library/module dependency needed by this file. |
| 11 | `` | Blank line used for readability / logical separation. |
| 12 | `# Base class for models` | Comment: developer note; no runtime effect. |
| 13 | `Base = declarative_base()` | Assignment: stores a computed value into a named variable for later use. |
| 14 | `` | Blank line used for readability / logical separation. |
| 15 | `` | Blank line used for readability / logical separation. |
| 16 | `class DatabaseManager:` | Defines class \`DatabaseManager\`. This introduces a new type with attributes/methods. |
| 17 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 18 | `    Manages database connections and sessions.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 19 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 20 | `    ` | Blank line used for readability / logical separation. |
| 21 | `    def __init__(self, config: Config, logger: ITSMLogger):` | Defines function \`__init__(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 22 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 23 | `        Initialize Database Manager.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 24 | `        ` | Blank line used for readability / logical separation. |
| 25 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 26 | `            config: SDK configuration` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 27 | `            logger: Logger instance` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 28 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 29 | `        self.config = config` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 30 | `        self.logger = logger` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 31 | `        self.engine: Optional[Any] = None` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 32 | `        self.session_factory: Optional[async_sessionmaker] = None` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 33 | `        self._initialized = False` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 34 | `    ` | Blank line used for readability / logical separation. |
| 35 | `    async def initialize(self) -> None:` | Defines async function \`initialize(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 36 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 37 | `        Initialize database connection.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 38 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 39 | `        try:` | Starts a \`try\` block: code that may throw, paired with \`except\` for error handling. |
| 40 | `            self.logger.info("Initializing database connection...")` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 41 | `            ` | Blank line used for readability / logical separation. |
| 42 | `            # Create async engine` | Comment: developer note; no runtime effect. |
| 43 | `            database_url = self.config.get_database_url()` | Assignment: stores a computed value into a named variable for later use. |
| 44 | `            self.engine = create_async_engine(` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 45 | `                database_url,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 46 | `                echo=self.config.log_level == "DEBUG",` | Assignment: stores a computed value into a named variable for later use. |
| 47 | `                pool_pre_ping=True,  # Verify connections before using` | Assignment: stores a computed value into a named variable for later use. |
| 48 | `                pool_size=5,` | Assignment: stores a computed value into a named variable for later use. |
| 49 | `                max_overflow=10` | Assignment: stores a computed value into a named variable for later use. |
| 50 | `            )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 51 | `            ` | Blank line used for readability / logical separation. |
| 52 | `            # Create session factory` | Comment: developer note; no runtime effect. |
| 53 | `            self.session_factory = async_sessionmaker(` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 54 | `                self.engine,` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 55 | `                class_=AsyncSession,` | Assignment: stores a computed value into a named variable for later use. |
| 56 | `                expire_on_commit=False` | Assignment: stores a computed value into a named variable for later use. |
| 57 | `            )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 58 | `            ` | Blank line used for readability / logical separation. |
| 59 | `            self._initialized = True` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 60 | `            self.logger.info("Database connection initialized")` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 61 | `            ` | Blank line used for readability / logical separation. |
| 62 | `        except Exception as e:` | Handles exceptions thrown from the \`try\` block; typically wraps/logs and recovers or re-raises. |
| 63 | `            self.logger.error(f"Database initialization failed: {e}", exc_info=True)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 64 | `            raise DatabaseError(f"Failed to initialize database: {e}") from e` | Raises an exception (signals an error/invalid state to the caller). |
| 65 | `    ` | Blank line used for readability / logical separation. |
| 66 | `    async def get_session(self) -> AsyncSession:` | Defines async function \`get_session(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 67 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 68 | `        Get database session.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 69 | `        ` | Blank line used for readability / logical separation. |
| 70 | `        Returns:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 71 | `            AsyncSession instance` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 72 | `            ` | Blank line used for readability / logical separation. |
| 73 | `        Raises:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 74 | `            DatabaseError: If not initialized` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 75 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 76 | `        if not self._initialized:` | Conditional branch: executes the block only when the condition is true. |
| 77 | `            raise DatabaseError("Database not initialized. Call initialize() first.")` | Raises an exception (signals an error/invalid state to the caller). |
| 78 | `        ` | Blank line used for readability / logical separation. |
| 79 | `        return self.session_factory()` | Returns a value from the current function (output of the function). |
| 80 | `    ` | Blank line used for readability / logical separation. |
| 81 | `    async def close(self) -> None:` | Defines async function \`close(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 82 | `        """Close database connections."""` | Docstring start/marker: describes module/class/function intent and usage. |
| 83 | `        if self.engine:` | Conditional branch: executes the block only when the condition is true. |
| 84 | `            await self.engine.dispose()` | Awaits an async operation; yields control to the event loop until completion. |
| 85 | `            self.logger.info("Database connections closed")` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 86 | `` | Blank line used for readability / logical separation. |
