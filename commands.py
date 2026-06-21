import os
import webbrowser
from memory import remember, recall

def execute_command(command):
    command = command.lower().strip()

    # MEMORY STORE
    if "remember that" in command:
        try:
            content = command.replace("remember that", "").strip()

            if " is " in content:
                key, value = content.split(" is ", 1)

                key = key.strip()
                value = value.strip()

                remember(key, value)

                return f"I will remember that {key} is {value}"
            else:
                return "Please say it like: remember that X is Y"

        except Exception as e:
            print("Error:", e)
            return "Something went wrong while saving memory"

    # MEMORY RECALL
    if command.startswith("what is"):
        key = command.replace("what is", "").strip()
        return recall(key)

    # OPEN WEBSITE
    if "open youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    if "open google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google"

    # GOOGLE SEARCH
    if "search for" in command:
        query = command.replace("search for", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching for {query}"

    # SYSTEM COMMANDS
    if "open chrome" in command:
        os.system("start chrome")
        return "Opening Chrome"

    if "open notepad" in command:
        os.system("notepad")
        return "Opening Notepad"

    return None
