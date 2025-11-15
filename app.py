from todo_app import add_task, list_tasks, remove_task
from chatgpt_client import ask_chatgpt

def run_cli():
    print("Welcome to To-Do ChatGPT App. Type 'help' for commands.")
    while True:
        user_input = input(">> ").strip()
        if user_input.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
        if user_input.startswith("add "):
            _, name, time_str = user_input.split(" ", 2)
            print(add_task(name, time_str))
        elif user_input.startswith("list"):
            print(list_tasks())
        elif user_input.startswith("remove "):
            _, name = user_input.split(" ",1)
            print(remove_task(name))
        elif user_input.startswith("ask "):
            # هذا الجزء يتكلم مع ChatGPT
            prompt = user_input[len("ask "):]
            answer = ask_chatgpt(prompt)
            print("ChatGPT:", answer)
        else:
            print("Unknown command. Use 'add <name> <time>', 'list', 'remove <name>', 'ask <question>', 'quit'.")

if __name__ == "__main__":
    run_cli()
