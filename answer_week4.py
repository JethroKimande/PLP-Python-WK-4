# Manual Python script for file handling without AI assistance.
# Demonstrates create, read, append, and update operations with exception handling.
# Run this script in a Python environment to test functionality.

def create_sample_file(filename):
    """Create a file with sample user data."""
    try:
        with open(filename, 'w') as f:
            f.write("Alice,25\nBob,30\nCharlie,35\n")
        print(f"Sample file '{filename}' created successfully.")
    except PermissionError:
        print("Error: Permission denied to create file.")
    except IOError as e:
        print(f"IO error during creation: {e}")

def read_file_contents(filename):
    """Read and display file contents."""
    try:
        with open(filename, 'r') as f:
            contents = f.read()
            if contents.strip():
                print("File contents:")
                print(contents)
            else:
                print("File is empty.")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except IOError as e:
        print(f"IO error during reading: {e}")

def append_user(filename):
    """Append a new user record to the file."""
    name = input("Enter name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return
    try:
        age = int(input("Enter age: ").strip())
        with open(filename, 'a') as f:
            f.write(f"{name},{age}\n")
        print(f"Appended '{name},{age}' to '{filename}'.")
    except ValueError:
        print("Error: Age must be an integer.")
    except IOError as e:
        print(f"IO error during append: {e}")

def update_user_age(filename):
    """Update the age for a specific user using a temporary file for safety."""
    name_to_update = input("Enter name to update: ").strip()
    if not name_to_update:
        print("Error: Name cannot be empty.")
        return
    try:
        new_age = int(input("Enter new age: ").strip())
    except ValueError:
        print("Error: Age must be an integer.")
        return
    
    temp_file = filename + '.tmp'
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
        
        updated = False
        for i, line in enumerate(lines):
            if line.strip().startswith(f"{name_to_update},"):
                lines[i] = f"{name_to_update},{new_age}\n"
                updated = True
                break
        
        if not updated:
            print(f"User '{name_to_update}' not found.")
            return
        
        with open(temp_file, 'w') as f:
            f.writelines(lines)
        
        # Replace original file safely
        import os
        os.replace(temp_file, filename)
        print(f"Updated age for '{name_to_update}' to {new_age}.")
        
        # Cleanup if needed (though replace handles it)
        if os.path.exists(temp_file):
            os.remove(temp_file)
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except IOError as e:
        print(f"IO error during update: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

def main():
    """Orchestrate the file operations."""
    filename = 'users.txt'
    print("Demonstrating manual file handling in Python.")
    
    create_sample_file(filename)
    print("\n--- Reading initial contents ---")
    read_file_contents(filename)
    
    print("\n--- Appending a user ---")
    append_user(filename)
    
    print("\n--- Updating a user ---")
    update_user_age(filename)
    
    print("\n--- Final contents ---")
    read_file_contents(filename)

if __name__ == "__main__":
    main()