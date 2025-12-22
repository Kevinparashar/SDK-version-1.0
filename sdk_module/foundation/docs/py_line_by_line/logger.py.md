# Line-by-line explanation: `foundation/py/logger.py`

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
| 2 | `Logging utilities for ITSM SDK.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 3 | `"""` | Docstring start/marker: describes module/class/function intent and usage. |
| 4 | `` | Blank line used for readability / logical separation. |
| 5 | `import logging` | Imports a library/module dependency needed by this file. |
| 6 | `import sys` | Imports a library/module dependency needed by this file. |
| 7 | `from typing import Optional` | Imports a library/module dependency needed by this file. |
| 8 | `from itsm_sdk.foundation.config import Config` | Imports a library/module dependency needed by this file. |
| 9 | `` | Blank line used for readability / logical separation. |
| 10 | `` | Blank line used for readability / logical separation. |
| 11 | `class ITSMLogger:` | Defines class \`ITSMLogger\`. This introduces a new type with attributes/methods. |
| 12 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 13 | `    Logger wrapper for SDK.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 14 | `    Provides structured logging with levels.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 15 | `    """` | Docstring start/marker: describes module/class/function intent and usage. |
| 16 | `    ` | Blank line used for readability / logical separation. |
| 17 | `    def __init__(self, config: Config, name: str = "itsm_sdk"):` | Defines function \`__init__(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 18 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 19 | `        Initialize logger.` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 20 | `        ` | Blank line used for readability / logical separation. |
| 21 | `        Args:` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 22 | `            config: SDK configuration` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 23 | `            name: Logger name` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 24 | `        """` | Docstring start/marker: describes module/class/function intent and usage. |
| 25 | `        self.config = config` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 26 | `        self.logger = logging.getLogger(name)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 27 | `        self.logger.setLevel(getattr(logging, config.log_level.upper()))` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 28 | `        ` | Blank line used for readability / logical separation. |
| 29 | `        # Create console handler` | Comment: developer note; no runtime effect. |
| 30 | `        console_handler = logging.StreamHandler(sys.stdout)` | Assignment: stores a computed value into a named variable for later use. |
| 31 | `        console_handler.setLevel(getattr(logging, config.log_level.upper()))` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 32 | `        ` | Blank line used for readability / logical separation. |
| 33 | `        # Create formatter` | Comment: developer note; no runtime effect. |
| 34 | `        formatter = logging.Formatter(` | Assignment: stores a computed value into a named variable for later use. |
| 35 | `            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 36 | `            datefmt='%Y-%m-%d %H:%M:%S'` | Assignment: stores a computed value into a named variable for later use. |
| 37 | `        )` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 38 | `        console_handler.setFormatter(formatter)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 39 | `        ` | Blank line used for readability / logical separation. |
| 40 | `        # Add handler if not already added` | Comment: developer note; no runtime effect. |
| 41 | `        if not self.logger.handlers:` | Conditional branch: executes the block only when the condition is true. |
| 42 | `            self.logger.addHandler(console_handler)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 43 | `        ` | Blank line used for readability / logical separation. |
| 44 | `        # Add file handler if log_file is specified` | Comment: developer note; no runtime effect. |
| 45 | `        if config.log_file:` | Conditional branch: executes the block only when the condition is true. |
| 46 | `            file_handler = logging.FileHandler(config.log_file)` | Assignment: stores a computed value into a named variable for later use. |
| 47 | `            file_handler.setLevel(getattr(logging, config.log_level.upper()))` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 48 | `            file_handler.setFormatter(formatter)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 49 | `            self.logger.addHandler(file_handler)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 50 | `    ` | Blank line used for readability / logical separation. |
| 51 | `    def debug(self, message: str, **kwargs) -> None:` | Defines function \`debug(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 52 | `        """Log debug message."""` | Docstring start/marker: describes module/class/function intent and usage. |
| 53 | `        self.logger.debug(message, extra=kwargs)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 54 | `    ` | Blank line used for readability / logical separation. |
| 55 | `    def info(self, message: str, **kwargs) -> None:` | Defines function \`info(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 56 | `        """Log info message."""` | Docstring start/marker: describes module/class/function intent and usage. |
| 57 | `        self.logger.info(message, extra=kwargs)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 58 | `    ` | Blank line used for readability / logical separation. |
| 59 | `    def warning(self, message: str, **kwargs) -> None:` | Defines function \`warning(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 60 | `        """Log warning message."""` | Docstring start/marker: describes module/class/function intent and usage. |
| 61 | `        self.logger.warning(message, extra=kwargs)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 62 | `    ` | Blank line used for readability / logical separation. |
| 63 | `    def error(self, message: str, exc_info: bool = False, **kwargs) -> None:` | Defines function \`error(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 64 | `        """Log error message."""` | Docstring start/marker: describes module/class/function intent and usage. |
| 65 | `        self.logger.error(message, exc_info=exc_info, extra=kwargs)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 66 | `    ` | Blank line used for readability / logical separation. |
| 67 | `    def critical(self, message: str, **kwargs) -> None:` | Defines function \`critical(...)\`. Inputs are parameters; output is via \`return\` and side effects. |
| 68 | `        """Log critical message."""` | Docstring start/marker: describes module/class/function intent and usage. |
| 69 | `        self.logger.critical(message, extra=kwargs)` | Executable statement: performs a runtime operation (call, expression, configuration, etc.). |
| 70 | `` | Blank line used for readability / logical separation. |
