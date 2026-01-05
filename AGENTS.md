# Python Variable Types Demo - Agent Guide

This repository contains a Python educational application demonstrating different variable types and scopes in Python through three different UI implementations.

## Project Overview

The project demonstrates:
- Environment variables (.env file)
- Global variables (module level)
- Class attributes
- Instance variables
- Local variables
- Function parameters

## Project Structure

```
py_var_demo/
├── .gitignore                    # Standard Python gitignore
├── AGENTS.md                     # This file
├── variable_demo_console.py      # Console-based demonstration
├── variable_demo_curses.py       # NCurses-based demonstration
└── variable_demo_tk.py           # Tkinter GUI demonstration
```

## Core Components

### VariableDemo Class
All three implementations share a common `VariableDemo` class that handles:
- Environment variable management (reads/writes .env file)
- Global variable modification
- Local variable demonstration
- Class/instance variable access

### UI Implementations
1. **Console** (`variable_demo_console.py`): Interactive text menu
2. **NCurses** (`variable_demo_curses.py`): Terminal-based TUI
3. **Tkinter** (`variable_demo_tk.py`): GUI application with fallback to console

## Dependencies

- **python-dotenv**: Required for loading environment variables from .env file
- **curses** (optional): For NCurses UI (standard library)
- **tkinter** (optional): For GUI UI (standard library)

## Running the Application

```bash
# Console version
python variable_demo_console.py

# NCurses version
python variable_demo_curses.py

# Tkinter version
python variable_demo_tk.py
```

## Key Implementation Details

### Environment Variable Handling
- Uses `.env` file for project-specific environment variables
- Can update both runtime environment and .env file
- Reloads environment after file updates

### Global Variable Access
- Demonstrates proper `global` keyword usage
- Shows modification and access patterns

### UI-specific Considerations
- Console version uses input/output with menu navigation
- NCurses version requires proper terminal handling and cleanup
- Tkinter version includes fallback to console if tkinter unavailable

## Testing the Application

There are no formal tests. Testing is done by:
1. Running each implementation
2. Verifying variable displays
3. Testing environment variable updates
4. Checking .env file changes

## Common Issues and Solutions

1. **NCurses not available**: Fallback to console version
2. **Tkinter not available**: Automatic fallback in variable_demo_tk.py
3. **Missing .env file**: Application will create/update when adding new variables
4. **Terminal too small**: NCurses version provides appropriate error message

## Adding New Variable Types

To add demonstrations of new variable types:
1. Extend `VariableDemo` class with new methods
2. Update UI implementations to include new options
3. Ensure consistency across all three UI versions

## File Organization

- All files are self-contained
- Shared functionality is in the `VariableDemo` class
- Each UI implementation handles its own presentation logic
- No external configuration files beyond .env