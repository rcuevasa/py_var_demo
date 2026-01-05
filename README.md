# Python Variable Types Demonstration

A Python educational application that demonstrates different types of variables and scopes through three different user interfaces.

## Overview

This project showcases the following variable types in Python:
- Environment variables (.env file)
- Global variables (module level)
- Class attributes
- Instance variables
- Local variables
- Function parameters

## User Interfaces

The application provides three different interfaces for exploring variable types:

1. **Console Interface** (`variable_demo_console.py`)
   - Interactive text-based menu
   - Works in any terminal
   - Simple and straightforward navigation

2. **NCurses Interface** (`variable_demo_curses.py`)
   - Terminal-based graphical interface
   - Keyboard navigation with arrow keys
   - Scrollable content display

3. **Tkinter GUI** (`variable_demo_tk.py`)
   - Graphical user interface with buttons and text area
   - Dialog boxes for user input
   - Automatic fallback to console if Tkinter is unavailable

## Requirements

- Python 3.6 or higher
- python-dotenv package (`pip install python-dotenv`)

## Installation

1. Clone or download this repository
2. Install the required dependency:

```bash
pip install python-dotenv
```

## Running the Application

Choose one of the following interfaces:

```bash
# Console version (works everywhere)
python variable_demo_console.py

# NCurses version (for terminal environments)
python variable_demo_curses.py

# GUI version (with fallback to console if needed)
python variable_demo_tk.py
```

## Features

- **View Variables**: Display all variable types and their current values
- **Update Environment Variables**: Add or modify environment variables in the .env file
- **Interactive Exploration**: Navigate through different variable scopes
- **Educational Examples**: See how variables behave in different contexts

## File Structure

```
py_var_demo/
├── .gitignore                    # Standard Python gitignore
├── README.md                     # This file
├── AGENTS.md                     # Development guide for AI agents
├── variable_demo_console.py      # Console-based demonstration
├── variable_demo_curses.py       # NCurses-based demonstration
└── variable_demo_tk.py           # Tkinter GUI demonstration
```

## Usage Examples

After starting any of the interfaces, you can:

1. View environment variables (from .env file and system)
2. Add or update environment variables
3. See global variables and how they're accessed
4. Explore class and instance variable differences
5. Understand local variable scope and function parameters
6. View a comprehensive overview of all variable types

## Environment Variables

The application looks for these environment variables in the `.env` file:
- `ENV_STRING`
- `ENV_NUMBER`
- `ENV_BOOLEAN`
- `ENV_SECRET`

If the `.env` file doesn't exist, it will be created when you add new environment variables.

## Troubleshooting

**NCurses Issues**:
- If your terminal doesn't support curses, use the console version instead
- Make sure your terminal is at least 40x10 characters

**Tkinter Issues**:
- If tkinter is not available, the GUI version will automatically fall back to console mode
- On some Linux systems, you may need to install it separately: `sudo apt-get install python3-tk`

**Permission Issues**:
- Ensure the application has permission to read/write the .env file in the project directory

## Learning Outcomes

After exploring this application, you'll understand:

- How different variable types are declared and used in Python
- The scope and lifetime of variables
- How to work with environment variables
- The difference between class attributes and instance variables
- How global variables are accessed and modified
- The behavior of local variables within functions

## Contributing

This is an educational project. To contribute:
1. Maintain consistency across all three interfaces
2. Add clear comments explaining variable concepts
3. Follow the existing code style
4. Test changes with all three interfaces