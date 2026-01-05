#!/usr/bin/env python3
"""
Enhanced console demonstration script showing different types of Python variables:
- Environment variables (.env file)
- Global variables
- Local variables
- Function parameters
- Class attributes
- Static variables
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Global variables (module level)
GLOBAL_STRING = "This is a global variable"
GLOBAL_NUMBER = 100
GLOBAL_LIST = ["global", "item1", "item2"]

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

class VariableDemoConsole:
    """Enhanced console interface to demonstrate variable types"""
    
    def __init__(self):
        self.demo = VariableDemo()
    
    def run(self):
        """Run the interactive console demo"""
        self.clear_screen()
        self.show_banner()
        
        while True:
            self.show_menu()
            choice = input("\nEnter your choice (0-6): ").strip()
            
            if choice == "0":
                self.clear_screen()
                print("Thank you for using Python Variable Types Demonstration!")
                break
            elif choice == "1":
                self.show_env_vars()
            elif choice == "2":
                self.update_env_var()
            elif choice == "3":
                self.show_global_vars()
            elif choice == "4":
                self.show_class_vars()
            elif choice == "5":
                self.show_local_vars()
            elif choice == "6":
                self.show_all_vars()
            else:
                print("Invalid choice. Please enter a number between 0 and 6.")
                input("Press Enter to continue...")
    
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_banner(self):
        """Display the application banner"""
        print("=" * 60)
        print(" " * 10 + "Python Variable Types Demonstration")
        print("=" * 60)
        print()
    
    def show_menu(self):
        """Display the main menu"""
        self.clear_screen()
        self.show_banner()
        print("Select an option:")
        print("1. Show Environment Variables")
        print("2. Update Environment Variable")
        print("3. Show Global Variables")
        print("4. Show Class/Instance Variables")
        print("5. Show Local Variables")
        print("6. Show All Variables")
        print("0. Exit")
    
    def show_env_vars(self):
        """Display environment variables"""
        self.clear_screen()
        self.show_section("Environment Variables (.env file and system env)")
        
        env_vars = self.demo.get_environment_variables()
        for key, value in env_vars.items():
            print(f"  {key}: {value}")
        
        input("\nPress Enter to return to menu...")
    
    def update_env_var(self):
        """Update an environment variable"""
        self.clear_screen()
        self.show_section("Update Environment Variable")
        
        key = input("Enter variable name: ").strip()
        value = input("Enter variable value: ").strip()
        
        if key and value:
            print("\nUpdating environment variable...")
            result1 = self.demo.update_env_var(key, value)
            result2 = self.demo.update_env_file(key, value)
            print(f"\n{result1}")
            print(f"{result2}")
        else:
            print("\nVariable name and value cannot be empty.")
        
        input("\nPress Enter to return to menu...")
    
    def show_global_vars(self):
        """Display global variables"""
        self.clear_screen()
        self.show_section("Global Variables (module level)")
        
        print(f"  GLOBAL_STRING: {GLOBAL_STRING}")
        print(f"  GLOBAL_NUMBER: {GLOBAL_NUMBER}")
        print(f"  GLOBAL_LIST: {GLOBAL_LIST}")
        
        input("\nPress Enter to return to menu...")
    
    def show_class_vars(self):
        """Display class and instance variables"""
        self.clear_screen()
        self.show_section("Class and Instance Variables")
        
        print(f"  CLASS_ATTRIBUTE: {self.demo.CLASS_ATTRIBUTE}")
        print(f"  instance_var: {self.demo.instance_var}")
        print(f"  number: {self.demo.number}")
        
        input("\nPress Enter to return to menu...")
    
    def show_local_vars(self):
        """Display local variables"""
        self.clear_screen()
        self.show_section("Local Variables and Function Parameters")
        
        local_vars = self.demo.demonstrate_local_variables("test_param", "test_default")
        for category, items in local_vars.items():
            print(f"\n  {category.upper()}:")
            if isinstance(items, dict):
                for key, value in items.items():
                    print(f"    {key}: {value}")
            else:
                print(f"    {items}")
        
        input("\nPress Enter to return to menu...")
    
    def show_all_vars(self):
        """Display all variable types"""
        self.clear_screen()
        self.show_section("All Variable Types")
        
        print("\n  ENVIRONMENT VARIABLES:")
        env_vars = self.demo.get_environment_variables()
        for key, value in env_vars.items():
            print(f"    {key}: {value}")
        
        print("\n  GLOBAL VARIABLES:")
        print(f"    GLOBAL_STRING: {GLOBAL_STRING}")
        print(f"    GLOBAL_NUMBER: {GLOBAL_NUMBER}")
        print(f"    GLOBAL_LIST: {GLOBAL_LIST}")
        
        print("\n  CLASS/INSTANCE VARIABLES:")
        print(f"    CLASS_ATTRIBUTE: {self.demo.CLASS_ATTRIBUTE}")
        print(f"    instance_var: {self.demo.instance_var}")
        print(f"    number: {self.demo.number}")
        
        print("\n  FUNCTION DEMONSTRATION:")
        local_vars = self.demo.demonstrate_local_variables("test_param", "test_default")
        for category, items in local_vars.items():
            if category == "parameters" or category == "local_variables":
                print(f"    {category.upper()}:")
                if isinstance(items, dict):
                    for key, value in items.items():
                        print(f"      {key}: {value}")
                else:
                    print(f"      {items}")
        
        input("\nPress Enter to return to menu...")
    
    def show_section(self, title):
        """Display a section header"""
        print("=" * 60)
        print(title)
        print("=" * 60)
        print()

def main():
    """Main function to run the demonstration"""
    demo = VariableDemoConsole()
    demo.run()

if __name__ == "__main__":
    main()