#!/usr/bin/env python3
"""
Demonstration script showing different types of Python variables using ncurses:
- Environment variables (.env file)
- Global variables
- Local variables
- Function parameters
- Class attributes
- Static variables
"""

import os
import sys
import signal
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Global variables (module level)
GLOBAL_STRING = "This is a global variable"
GLOBAL_NUMBER = 100
GLOBAL_LIST = ["global", "item1", "item2"]

try:
    import curses
    HAS_CURSES = True
except ImportError:
    HAS_CURSES = False

class VariableDemo:
    """Class to demonstrate different variable types and scopes"""
    
    # Class attribute (shared by all instances)
    CLASS_ATTRIBUTE = "This is a class attribute"
    
    def __init__(self):
        # Instance variables
        self.instance_var = "This is an instance variable"
        self.number = 50
        
    def demonstrate_local_variables(self, param1, param2="default"):
        """Demonstrate local variables and function parameters"""
        # Local variables
        local_string = "This is a local variable"
        local_number = 25
        
        result = {
            "parameters": {
                "param1": param1,
                "param2": param2
            },
            "local_variables": {
                "local_string": local_string,
                "local_number": local_number
            },
            "access_to_globals": {
                "GLOBAL_STRING": GLOBAL_STRING,
                "GLOBAL_NUMBER": GLOBAL_NUMBER,
                "GLOBAL_LIST": GLOBAL_LIST
            },
            "access_to_instance": {
                "instance_var": self.instance_var,
                "number": self.number
            },
            "access_to_class": {
                "CLASS_ATTRIBUTE": self.CLASS_ATTRIBUTE
            }
        }
        
        # Try to modify global
        global_modified = self.modify_global()
        result["modified_global"] = global_modified
        
        return result
    
    def modify_global(self):
        """Demonstrate modifying a global variable"""
        global GLOBAL_STRING
        original = GLOBAL_STRING
        GLOBAL_STRING = "Global variable modified!"
        return {"original": original, "modified": GLOBAL_STRING}
    
    def update_env_var(self, key, value):
        """Update an environment variable"""
        os.environ[key] = str(value)
        return f"Environment variable {key} set to {value}"
    
    def update_env_file(self, key, value):
        """Update an environment variable in the .env file"""
        try:
            # Read current .env file
            env_lines = []
            with open('.env', 'r') as f:
                env_lines = f.readlines()
            
            # Find and update the variable or add new one
            var_found = False
            new_lines = []
            for line in env_lines:
                # Check if line contains the key (with proper key=value format)
                if '=' in line:
                    line_key = line.split('=')[0].strip()
                    if line_key == key:
                        new_lines.append(f"{key}={value}\n")
                        var_found = True
                    else:
                        new_lines.append(line)
                else:
                    new_lines.append(line)
            
            # Add new variable if not found
            if not var_found:
                new_lines.append(f"{key}={value}\n")
            
            # Write back to file
            with open('.env', 'w') as f:
                f.writelines(new_lines)
            
            # Reload environment variables
            load_dotenv(override=True)
            return f"Updated {key}={value} in .env file"
        except Exception as e:
            return f"Error updating .env file: {str(e)}"
    
    def get_environment_variables(self):
        """Get and display environment variables"""
        env_vars = {
            "ENV_STRING": os.getenv("ENV_STRING", "Not found"),
            "ENV_NUMBER": os.getenv("ENV_NUMBER", "Not found"),
            "ENV_BOOLEAN": os.getenv("ENV_BOOLEAN", "Not found"),
            "ENV_SECRET": os.getenv("ENV_SECRET", "Not found"),
            "PATH": os.getenv("PATH", "Not found"),
            "HOME": os.getenv("HOME", "Not found")
        }
        return env_vars

class VariableDemoCurses:
    """NCurses interface to demonstrate variable types"""
    
    def __init__(self):
        self.demo = VariableDemo()
        self.stdscr = None
        self.menu_win = None
        self.content_win = None
        self.status_win = None
        self.current_menu = "main"
        self.content = []
        self.input_mode = False
        self.input_prompt = ""
        self.input_value = ""
        self.selected_option = 0
        self.env_var_name = ""
        self.content_scroll = 0  # Track scroll position in content window
        
        # Set up signal handlers for clean exit
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """Handle signals for clean exit"""
        self.cleanup()
        sys.exit(0)
    
    def start(self):
        """Initialize curses and run the interface"""
        if not HAS_CURSES:
            print("Curses module is not available. This application requires curses to run.")
            sys.exit(1)
        
        try:
            # Initialize main screen
            self.stdscr = curses.initscr()
            # Initialize curses settings
            curses.noecho()
            curses.cbreak()
            self.stdscr.keypad(True)
            curses.curs_set(0)
            
            # Use def_prog_mode and reset_prog_mode for better terminal handling
            curses.def_prog_mode()
            
            # Check if terminal supports colors
            if curses.has_colors():
                curses.start_color()
                curses.use_default_colors()
                # Use simple standard terminal colors
                curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_CYAN)        # Inactive/Dimmed (white text on cyan background)
                curses.init_pair(2, curses.COLOR_WHITE, curses.COLOR_BLACK)        # Selected/Reverse
                curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLUE)        # Title
            
            # Get terminal dimensions
            h, w = self.stdscr.getmaxyx()
            
            # Get terminal dimensions
            h, w = self.stdscr.getmaxyx()
            
            # Ensure terminal is large enough
            if h < 10 or w < 40:
                raise Exception("Terminal too small. Please resize your terminal.")
            
            # Calculate menu size based on options
            menu_options = [
                "Show Environment Variables",
                "Update Environment Variable",
                "Show Global Variables",
                "Show Class/Instance Variables",
                "Show Local Variables",
                "Show All Variables",
                "Exit"
            ]
            menu_height = len(menu_options) + 4  # +4 for borders and title spacing
            status_height = max(2, int(h * 0.1))
            content_height = max(5, h - menu_height - status_height - 2)  # Leave space for borders
            
            # Make sure windows fit
            if menu_height + content_height + status_height + 2 > h:
                menu_height = max(5, h // 3)
                status_height = 2
                content_height = h - menu_height - status_height - 2
            
            self.menu_win = curses.newwin(menu_height, w-2, 1, 1)
            self.content_win = curses.newwin(content_height, w-2, menu_height+1, 1)
            self.status_win = curses.newwin(status_height, w-2, menu_height+content_height+1, 1)
            
            # Enable keypad for menu window
            self.menu_win.keypad(True)
            
            # Initialize with a welcome message in content window
            self.content = [
                "Welcome to Python Variable Types Demonstration",
                "",
                "This application demonstrates different types of Python variables:",
                "1. Environment Variables (.env file)",
                "2. Global Variables (module level)",
                "3. Class Attributes",
                "4. Instance Variables",
                "5. Local Variables",
                "6. Function Parameters",
                "",
                "Use the menu above to explore each type of variable.",
                "",
                "You can also update environment variables using the menu option."
            ]
            self.current_menu = "main"
            
            self.main_loop()
        except Exception as e:
            self.cleanup()
            print(f"Error: {e}")
            sys.exit(1)
        except KeyboardInterrupt:
            self.cleanup()
            print("\nProgram interrupted.")
            sys.exit(0)
    
    def cleanup(self):
        """Clean up curses and restore terminal state"""
        try:
            if self.stdscr:
                # Restore terminal settings in correct order
                curses.nocbreak()
                curses.echo()
                curses.curs_set(1)  # Show cursor
                self.stdscr.keypad(False)
                curses.endwin()
        except:
            pass
        
        # Always try to reset terminal completely
        try:
            os.system('reset')
        except:
            try:
                os.system('stty sane')
            except:
                pass
    
    def main_loop(self):
        """Main application loop"""
        try:
            while True:
                self.draw()
                
                # Get input from the appropriate window
                if self.input_mode:
                    # Use content_win for input
                    c = self.content_win.getch()
                else:
                    # Use menu_win for navigation
                    c = self.menu_win.getch()
                
                if self.input_mode:
                    self.handle_input(c)
                elif c == 9:  # TAB key
                    # Toggle between main menu and results
                    if self.current_menu == "main":
                        self.current_menu = "results"
                    elif self.current_menu == "results":
                        # Only switch to results if there's content to show
                        self.current_menu = "main"
                else:
                    self.handle_menu(c)
                
                if c == ord('q') or c == ord('Q'):
                    break
        except curses.error:
            pass
        except KeyboardInterrupt:
            pass
        finally:
            self.cleanup()
    
    def handle_input(self, c):
        """Handle text input"""
        if c == curses.KEY_ENTER or c == 10:  # Enter key
            self.process_input()
        elif c == 27:  # Escape key
            self.input_mode = False
            self.input_value = ""
            curses.curs_set(0)
            self.current_menu = "main"
        elif c == curses.KEY_BACKSPACE or c == 127:  # Backspace
            if self.input_value:
                self.input_value = self.input_value[:-1]
        elif 32 <= c <= 126:  # Printable characters
            self.input_value += chr(c)
    
    def process_input(self):
        """Process the input value"""
        if self.current_menu == "update_env_var_name":
            self.env_var_name = self.input_value
            self.current_menu = "update_env_var_value"
            self.input_mode = True
            self.input_prompt = "Enter variable value: "
            self.input_value = ""  # Clear input for new value
            curses.curs_set(1)  # Show cursor for input
        elif self.current_menu == "update_env_var_value":
            key = self.env_var_name
            value = self.input_value
            if key and value:
                result1 = self.demo.update_env_var(key, value)
                result2 = self.demo.update_env_file(key, value)
                self.content = [
                    "Environment Variable Update Results:",
                    "=====================================",
                    result1,
                    result2,
                    "",
                    "Press any key to return to menu..."
                ]
            else:
                self.content = [
                    "Environment Variable Update Failed:",
                    "================================",
                    "Variable name or value cannot be empty.",
                    "",
                    "Press any key to return to menu..."
                ]
            self.current_menu = "results"
    
    def handle_menu(self, c):
        """Handle menu navigation"""
        if self.current_menu == "main":
            if c == curses.KEY_UP:
                self.selected_option = max(0, self.selected_option - 1)
            elif c == curses.KEY_DOWN:
                max_options = len(self.get_menu_options()) - 1
                self.selected_option = min(max_options, self.selected_option + 1)
            elif c == curses.KEY_ENTER or c == 10:  # Enter key
                self.execute_menu_option()
        elif self.current_menu == "results":
            # Handle scrolling in results window
            if c in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_PPAGE, curses.KEY_NPAGE]:
                # Get window dimensions
                content_h = self.content_win.getmaxyx()[0]
                
                # Determine viewable lines based on whether we need a scroll indicator
                if len(self.content) > content_h - 2:
                    viewable_lines = content_h - 3  # Leave space for scroll indicator
                else:
                    viewable_lines = content_h - 2
                
                page_size = max(1, viewable_lines - 1)  # Leave one line visible for context, minimum 1
                
                # Only scroll for these specific keys
                if c == curses.KEY_UP:
                    self.content_scroll = max(0, self.content_scroll - 1)
                elif c == curses.KEY_DOWN:
                    max_scroll = max(0, len(self.content) - viewable_lines)
                    self.content_scroll = min(max_scroll, self.content_scroll + 1)
                elif c == curses.KEY_PPAGE:  # Page up
                    self.content_scroll = max(0, self.content_scroll - page_size)
                elif c == curses.KEY_NPAGE:  # Page down
                    max_scroll = max(0, len(self.content) - viewable_lines)
                    self.content_scroll = min(max_scroll, self.content_scroll + page_size)
            elif c == 9:  # TAB key - handled in main loop
                pass  # Don't do anything, let main loop handle TAB
            else:
                # Any other key returns to menu
                self.current_menu = "main"
                self.content_scroll = 0  # Reset scroll position
    
    def get_menu_options(self):
        """Get menu options based on current context"""
        return [
                "Show Environment Variables",
                "Update Environment Variable",
                "Show Global Variables",
                "Show Class/Instance Variables",
                "Show Local Variables",
                "Show All Variables",
                "Exit"
            ]
    
    def execute_menu_option(self):
        """Execute the selected menu option"""
        options = self.get_menu_options()
        selected = options[self.selected_option]

        self.current_menu = "results"
        
        if selected == "Show Environment Variables":
            self.show_env_vars()
        elif selected == "Update Environment Variable":
            self.current_menu = "update_env_var_name"
            self.input_mode = True
            self.input_prompt = "Enter variable name: "
            self.input_value = ""  # Clear input
            curses.curs_set(1)  # Show cursor for input
        elif selected == "Show Global Variables":
            self.show_global_vars()
        elif selected == "Show Class/Instance Variables":
            self.show_class_vars()
        elif selected == "Show Local Variables":
            self.show_local_vars()
        elif selected == "Show All Variables":
            self.show_all_vars()
        elif selected == "Exit":
            sys.exit(0)
    
    def show_env_vars(self):
        """Display environment variables"""
        env_vars = self.demo.get_environment_variables()
        self.content = [
            "Environment Variables (.env file and system env):",
            "===================================================",
        ]
        for key, value in env_vars.items():
            self.content.append(f"  {key}: {value}")
        self.content.extend(["", "Press any key to return to menu..."])
        self.content_scroll = 0  # Reset scroll position
        self.current_menu = "results"
    
    def show_global_vars(self):
        """Display global variables"""
        self.content = [
            "Global Variables (module level):",
            "=================================",
            f"  GLOBAL_STRING: {GLOBAL_STRING}",
            f"  GLOBAL_NUMBER: {GLOBAL_NUMBER}",
            f"  GLOBAL_LIST: {GLOBAL_LIST}",
            "",
            "Press any key to return to menu..."
        ]
        self.content_scroll = 0  # Reset scroll position
        self.current_menu = "results"
    
    def show_class_vars(self):
        """Display class and instance variables"""
        self.content = [
            "Class and Instance Variables:",
            "=============================",
            f"  CLASS_ATTRIBUTE: {self.demo.CLASS_ATTRIBUTE}",
            f"  instance_var: {self.demo.instance_var}",
            f"  number: {self.demo.number}",
            "",
            "Press any key to return to menu..."
        ]
        self.content_scroll = 0  # Reset scroll position
        self.current_menu = "results"
    
    def show_local_vars(self):
        """Display local variables"""
        local_vars = self.demo.demonstrate_local_variables("test_param", "test_default")
        self.content = [
            "Local Variables and Function Parameters:",
            "========================================",
        ]
        for category, items in local_vars.items():
            self.content.append(f"  {category.upper()}:")
            if isinstance(items, dict):
                for key, value in items.items():
                    self.content.append(f"    {key}: {value}")
            else:
                self.content.append(f"    {items}")
        self.content.extend(["", "Press any key to return to menu..."])
        self.content_scroll = 0  # Reset scroll position
        self.current_menu = "results"
    
    def show_all_vars(self):
        """Display all variable types"""
        self.content = [
            "All Variable Types:",
            "===================",
            "",
            "ENVIRONMENT VARIABLES:",
        ]
        env_vars = self.demo.get_environment_variables()
        for key, value in env_vars.items():
            self.content.append(f"  {key}: {value}")
        
        self.content.extend([
            "",
            "GLOBAL VARIABLES:",
            f"  GLOBAL_STRING: {GLOBAL_STRING}",
            f"  GLOBAL_NUMBER: {GLOBAL_NUMBER}",
            f"  GLOBAL_LIST: {GLOBAL_LIST}",
            "",
            "CLASS VARIABLES:",
            f"  CLASS_ATTRIBUTE: {self.demo.CLASS_ATTRIBUTE}",
            f"  instance_var: {self.demo.instance_var}",
            f"  number: {self.demo.number}",
            "",
            "FUNCTION DEMONSTRATION:",
        ])
        
        # Add function demonstration content
        local_vars = self.demo.demonstrate_local_variables("test_param", "test_default")
        for category, items in local_vars.items():
            self.content.append(f"  {category}:")
            if isinstance(items, dict):
                for key, value in items.items():
                    self.content.append(f"    {key}: {value}")
            else:
                self.content.append(f"    {items}")
        
        self.content.extend([
            "",
            "Press any key to return to menu..."
        ])
        self.content_scroll = 0  # Reset scroll position
        self.current_menu = "results"
    
    def draw(self):
        """Draw the interface"""
        if not self.stdscr:
            return
            
        try:
            # Draw main screen border and title
            # Clear screen first
            self.stdscr.clear()
            h, w = self.stdscr.getmaxyx()
            
            # Draw border FIRST to create frame
            self.stdscr.border(0)
            
            # Draw title INSIDE border
            title = "Python Variable Types Demonstration (NCurses)"
            title_len = len(title)
            if title_len < w - 4:
                self.stdscr.addstr(0, (w - title_len) // 2, title, curses.A_BOLD)
            else:
                self.stdscr.addstr(0, 2, title[:w-4], curses.A_BOLD)
            
            self.stdscr.noutrefresh()  # Refresh main screen FIRST
            
            # Then draw menu window - ALWAYS draw menu window
            if self.menu_win:
                self.menu_win.clear()
                self.menu_win.border()
                
                menu_title = f"Menu Options"
                menu_w = self.menu_win.getmaxyx()[1]
                
                # Don't fill the background - let menu options show normally
                # Just set the background color when in results mode
                # The menu options will be drawn with the appropriate color
                
                # Determine menu title color - ALWAYS visible!
                if curses.has_colors():
                    title_color = curses.A_BOLD  # Always bold, no background
                else:
                    title_color = curses.A_BOLD
                
                self.menu_win.addstr(0, (menu_w - len(menu_title) - 2) // 2, menu_title, title_color)
                
                # Always draw menu options in all modes except input mode
                if not self.input_mode:

                    options = self.get_menu_options()
                    start_y = 2
                    menu_h = self.menu_win.getmaxyx()[0]
                    
                    for i, option in enumerate(options):
                        if i < menu_h - 4:  # Ensure we don't exceed window height
                            x = 1
                            y = start_y + i

                            # Choose color based on state
                            if curses.has_colors():
                                if self.current_menu == "main":
                                    # Active menu state
                                    if i == self.selected_option:
                                        color = curses.A_REVERSE | curses.A_BOLD  # Only selected gets reverse
                                    else:
                                        color = curses.A_BOLD  # Normal - no background
                                else:
                                    # Results mode - dimmed but visible
                                    if i == self.selected_option:
                                        color = curses.A_DIM | curses.A_REVERSE # Still highlighted when selected
                                    else:
                                        color = curses.A_DIM 
                            else:
                                # Fallback without colors
                                if self.current_menu == "main":
                                    if i == self.selected_option:
                                        color = curses.A_REVERSE | curses.A_BOLD
                                    else:
                                        color = curses.A_BOLD
                                else:
                                    # Results mode
                                    if i == self.selected_option:
                                        color = curses.A_REVERSE | curses.A_BOLD  # Still highlighted when selected
                                    else:
                                        color = curses.A_BOLD  # Normal text, dimmed by not being bold
                            
                            self.menu_win.addstr(y, x, f"  {option}", color)                         
                # Always refresh menu window
                self.menu_win.noutrefresh()
            
            # Then draw content window
            if self.content_win:
                self.content_win.clear()
                self.content_win.border()
                
                if self.input_mode:
                    # Input mode
                    content_title = "Input"
                    content_w = self.content_win.getmaxyx()[1]
                    self.content_win.addstr(0, (content_w - len(content_title) - 2) // 2, content_title, curses.A_BOLD)
                    
                    input_y = max(1, min(self.content_win.getmaxyx()[0] - 4, self.content_win.getmaxyx()[0] // 2))
                    self.content_win.addstr(input_y, 2, self.input_prompt)
                    
                    # Show current input (variable name or value)
                    if self.current_menu == "update_env_var_value":
                        # When entering value, show what we're updating
                        display_text = f"{self.env_var_name} = {self.input_value}"
                    else:
                        display_text = self.input_value
                    
                    self.content_win.addstr(input_y + 1, 2, display_text)
                    # Don't refresh here, use noutrefresh for batch updating
                    self.content_win.noutrefresh()
                    
                    # Move cursor after drawing and before doupdate
                    self.content_win.move(input_y + 1, 2 + len(display_text))
                    curses.curs_set(1)
                    return  # Skip other drawing when in input mode to avoid cursor issues
                else:
                    # Content display
                    content_title = "Results"
                    content_w = self.content_win.getmaxyx()[1]
                    self.content_win.addstr(0, (content_w - len(content_title) - 2) // 2, content_title, curses.A_BOLD)
                    
                    content_h = self.content_win.getmaxyx()[0]
                    # Reserve one line for scroll indicator if needed
                    if len(self.content) > content_h - 2:
                        viewable_lines = content_h - 3  # Leave space for scroll indicator
                    else:
                        viewable_lines = content_h - 2
                    
                    # Display content with scrolling
                    display_content = self.content[self.content_scroll:self.content_scroll + viewable_lines]
                    for i, line in enumerate(display_content):
                        if i < viewable_lines:
                            self.content_win.addstr(i + 1, 1, line[:content_w-2])
                    
                    # Add scroll indicator if content is longer than window
                    if len(self.content) > viewable_lines:
                        scroll_text = f"Lines {self.content_scroll + 1}-{min(self.content_scroll + viewable_lines, len(self.content))} of {len(self.content)}"
                        self.content_win.addstr(viewable_lines + 1, 2, scroll_text, curses.A_DIM)
                
                # Don't refresh here, use noutrefresh for batch updating
                self.content_win.noutrefresh()
            
            # Finally draw status window
            if self.status_win:
                self.status_win.clear()
                self.status_win.border()
                
                if self.input_mode:
                    instructions = "Enter to confirm, Escape to cancel"
                elif self.current_menu == "main":
                    instructions = "Use arrow keys to navigate, Enter to select, TAB to switch to results, Q to quit"
                elif self.current_menu == "results":
                    instructions = "Arrow keys to scroll, TAB to switch to menu, any other key to return to menu"
                else:
                    instructions = "Q to quit"
                
                status_w = self.status_win.getmaxyx()[1]
                self.status_win.addstr(0, (status_w - len(instructions) - 2) // 2, instructions, curses.A_DIM)
                
                # Don't refresh here, use noutrefresh for batch updating
                self.status_win.noutrefresh()
            
            # Call doupdate() to refresh all windows at once
            curses.doupdate()
            
        except curses.error:
            pass  # Handle any curses drawing errors
    


def main():
    """Main function to run the demonstration"""
    demo = VariableDemoCurses()
    demo.start()

if __name__ == "__main__":
    main()
