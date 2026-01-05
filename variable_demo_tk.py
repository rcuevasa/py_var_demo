#!/usr/bin/env python3
"""
Demonstration script showing different types of Python variables:
- Environment variables (.env file)
- Global variables
- Local variables
- Function parameters
- Class attributes
- Static variables
"""

import os
import sys
import tkinter
try:
    import tkinter as tk
    from tkinter import ttk, scrolledtext
    HAS_TKINTER = True
except ImportError:
    HAS_TKINTER = False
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

class VariableDemoGUI:
    """GUI application to demonstrate variable types"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Python Variable Types Demonstration")
        self.root.geometry("900x700")
        
        self.demo = VariableDemo()
        
        self.create_widgets()
        self.display_all_variables()
    
    def create_widgets(self):
        """Create GUI widgets"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(5, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Python Variable Types Demonstration", 
                                font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Buttons
        env_button = ttk.Button(main_frame, text="Show Environment Variables", 
                               command=self.show_env_vars)
        env_button.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        update_env_button = ttk.Button(main_frame, text="Update Environment Variable", 
                                      command=self.update_env_var)
        update_env_button.grid(row=1, column=1, sticky=tk.W, pady=5)
        
        global_button = ttk.Button(main_frame, text="Show Global Variables", 
                                  command=self.show_global_vars)
        global_button.grid(row=2, column=0, sticky=tk.W, pady=5)
        
        local_button = ttk.Button(main_frame, text="Show Local Variables", 
                                 command=self.show_local_vars)
        local_button.grid(row=3, column=0, sticky=tk.W, pady=5)
        
        class_button = ttk.Button(main_frame, text="Show Class/Instance Variables", 
                                 command=self.show_class_vars)
        class_button.grid(row=3, column=1, sticky=tk.W, pady=5)
        
        all_button = ttk.Button(main_frame, text="Show All Variables", 
                               command=self.display_all_variables)
        all_button.grid(row=4, column=0, columnspan=2, pady=10)
        
        # Text area to display results
        self.text_area = scrolledtext.ScrolledText(main_frame, width=80, height=30, 
                                                  wrap=tk.WORD)
        self.text_area.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    def show_env_vars(self):
        """Display environment variables"""
        env_vars = self.demo.get_environment_variables()
        self.display_result("Environment Variables (.env file and system env):", env_vars)
    
    def update_env_var(self):
        """Update an environment variable"""
        if HAS_TKINTER:
            # Create input dialog
            dialog = tk.Toplevel(self.root)
            dialog.title("Update Environment Variable")
            dialog.geometry("400x150")
            
            ttk.Label(dialog, text="Variable Name:").grid(row=0, column=0, padx=5, pady=5)
            key_entry = ttk.Entry(dialog, width=30)
            key_entry.grid(row=0, column=1, padx=5, pady=5)
            
            ttk.Label(dialog, text="Variable Value:").grid(row=1, column=0, padx=5, pady=5)
            value_entry = ttk.Entry(dialog, width=30)
            value_entry.grid(row=1, column=1, padx=5, pady=5)
            
            def update_var():
                key = key_entry.get()
                value = value_entry.get()
                if key and value:
                    # Update in current environment
                    result1 = self.demo.update_env_var(key, value)
                    # Update in .env file
                    result2 = self.demo.update_env_file(key, value)
                    self.display_result("Environment Variable Update:", 
                                      {"result1": result1, "result2": result2})
                    dialog.destroy()
            
            ttk.Button(dialog, text="Update", command=update_var).grid(row=2, column=0, columnspan=2, pady=10)
    
    def show_global_vars(self):
        """Display global variables"""
        global_vars = {
            "GLOBAL_STRING": GLOBAL_STRING,
            "GLOBAL_NUMBER": GLOBAL_NUMBER,
            "GLOBAL_LIST": GLOBAL_LIST
        }
        self.display_result("Global Variables (module level):", global_vars)
    
    def show_local_vars(self):
        """Display local variables"""
        result = self.demo.demonstrate_local_variables("parameter_value", "custom_default")
        self.display_result("Local Variables and Function Parameters:", result)
    
    def show_class_vars(self):
        """Display class and instance variables"""
        class_vars = {
            "Class Attribute (CLASS_ATTRIBUTE)": self.demo.CLASS_ATTRIBUTE,
            "Instance Variable (instance_var)": self.demo.instance_var,
            "Instance Variable (number)": self.demo.number
        }
        self.display_result("Class and Instance Variables:", class_vars)
    
    def display_all_variables(self):
        """Display all variable types"""
        all_vars = {
            "Environment Variables": self.demo.get_environment_variables(),
            "Global Variables": {
                "GLOBAL_STRING": GLOBAL_STRING,
                "GLOBAL_NUMBER": GLOBAL_NUMBER,
                "GLOBAL_LIST": GLOBAL_LIST
            },
            "Class Variables": {
                "CLASS_ATTRIBUTE": self.demo.CLASS_ATTRIBUTE,
                "instance_var": self.demo.instance_var,
                "number": self.demo.number
            },
            "Function Demonstration": self.demo.demonstrate_local_variables("test_param", "test_default")
        }
        
        self.display_result("All Variable Types Demonstration:", all_vars)
    
    def display_result(self, title, data):
        """Display formatted result in text area"""
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, f"{title}\n")
        self.text_area.insert(tk.END, "=" * 50 + "\n\n")
        
        self.format_and_display(data, "")
    
    def format_and_display(self, data, indent=""):
        """Recursively format and display nested dictionaries"""
        if isinstance(data, dict):
            for key, value in data.items():
                if isinstance(value, dict):
                    self.text_area.insert(tk.END, f"{indent}{key}:\n")
                    self.format_and_display(value, indent + "  ")
                else:
                    self.text_area.insert(tk.END, f"{indent}{key}: {value}\n")
        elif isinstance(data, list):
            for i, item in enumerate(data):
                self.text_area.insert(tk.END, f"{indent}[{i}]: {item}\n")
        else:
            self.text_area.insert(tk.END, f"{indent}{data}\n")
        
        self.text_area.insert(tk.END, "\n")

def main():
    """Main function to run the demonstration"""
    if HAS_TKINTER:
        root = tk.Tk()
        app = VariableDemoGUI(root)
        root.mainloop()
    else:
        # Fallback to console mode if tkinter is not available
        print("Tkinter not available. Running in console mode.\n")
        demo = VariableDemo()
        
        # Interactive console mode
        while True:
            print("\n" + "=" * 50)
            print("Python Variable Types Demonstration")
            print("=" * 50)
            print("1. Show Environment Variables")
            print("2. Update Environment Variable")
            print("3. Show Global Variables")
            print("4. Show Class/Instance Variables")
            print("5. Show Local Variables")
            print("6. Show All Variables")
            print("0. Exit")
            
            choice = input("\nEnter your choice (0-6): ")
            
            if choice == "0":
                break
            elif choice == "1":
                print("\n" + "=" * 50)
                print("ENVIRONMENT VARIABLES (.env file and system env):")
                print("=" * 50)
                env_vars = demo.get_environment_variables()
                for key, value in env_vars.items():
                    print(f"{key}: {value}")
            elif choice == "2":
                key = input("Enter variable name: ")
                value = input("Enter variable value: ")
                if key and value:
                    result1 = demo.update_env_var(key, value)
                    result2 = demo.update_env_file(key, value)
                    print(f"\n{result1}")
                    print(f"{result2}")
            elif choice == "3":
                print("\n" + "=" * 50)
                print("GLOBAL VARIABLES (module level):")
                print("=" * 50)
                print(f"GLOBAL_STRING: {GLOBAL_STRING}")
                print(f"GLOBAL_NUMBER: {GLOBAL_NUMBER}")
                print(f"GLOBAL_LIST: {GLOBAL_LIST}")
            elif choice == "4":
                print("\n" + "=" * 50)
                print("CLASS AND INSTANCE VARIABLES:")
                print("=" * 50)
                print(f"CLASS_ATTRIBUTE: {demo.CLASS_ATTRIBUTE}")
                print(f"instance_var: {demo.instance_var}")
                print(f"number: {demo.number}")
            elif choice == "5":
                print("\n" + "=" * 50)
                print("LOCAL VARIABLES AND FUNCTION PARAMETERS:")
                print("=" * 50)
                local_vars = demo.demonstrate_local_variables("test_param", "test_default")
                for category, items in local_vars.items():
                    print(f"\n{category.upper()}:")
                    if isinstance(items, dict):
                        for key, value in items.items():
                            print(f"  {key}: {value}")
                    else:
                        print(f"  {items}")
            elif choice == "6":
                print("\n" + "=" * 50)
                print("ALL VARIABLE TYPES:")
                print("=" * 50)
                
                print("\nENVIRONMENT VARIABLES:")
                env_vars = demo.get_environment_variables()
                for key, value in env_vars.items():
                    print(f"  {key}: {value}")
                
                print("\nGLOBAL VARIABLES:")
                print(f"  GLOBAL_STRING: {GLOBAL_STRING}")
                print(f"  GLOBAL_NUMBER: {GLOBAL_NUMBER}")
                print(f"  GLOBAL_LIST: {GLOBAL_LIST}")
                
                print("\nCLASS/INSTANCE VARIABLES:")
                print(f"  CLASS_ATTRIBUTE: {demo.CLASS_ATTRIBUTE}")
                print(f"  instance_var: {demo.instance_var}")
                print(f"  number: {demo.number}")
            else:
                print("Invalid choice. Please enter a number between 0 and 6.")

if __name__ == "__main__":
    main()
