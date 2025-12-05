# File-Based To-Do List Program

import os

TODO_FILE = 'todos.txt'

def load_todos():
    """Load to-do items from file."""
    todos = []
    try:
        with open(TODO_FILE, 'r') as f:
            for line in f:
                todos.append(line.strip())
    except FileNotFoundError:
        pass  # File doesn't exist yet, return empty list
    except Exception as e:
        print(f"Error loading todos: {e}")
    return todos

def save_todos(todos):
    """Save to-do items to file."""
    try:
        with open(TODO_FILE, 'w') as f:
            for todo in todos:
                f.write(todo + '\n')
    except Exception as e:
        print(f"Error saving todos: {e}")

def add_todo(todos):
    """Add a new to-do item."""
    item = input("Enter a to-do item: ").strip()
    if item:
        todos.append(item)
        save_todos(todos)
        print("To-do item added!")
    else:
        print("Item cannot be empty.")

def view_todos(todos):
    """Display all to-do items."""
    if not todos:
        print("No to-do items found.")
    else:
        print("\nTo-Do List:")
        for i, todo in enumerate(todos, 1):
            print(f"{i}. {todo}")

def main():
    """Main menu-driven interface."""
    todos = load_todos()
    while True:
        print("\nTo-Do List Menu:")
        print("1. Add To-Do")
        print("2. View To-Dos")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == '1':
            add_todo(todos)
        elif choice == '2':
            view_todos(todos)
        elif choice == '3':
            print("Exiting To-Do List. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-3.")

if __name__ == "__main__":
    main()
