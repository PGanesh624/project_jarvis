from voice import listen, speak
from brain import ask_jarvis
from commands import execute_command

def run():
    speak("Jarvis is online")

    while True:
        user = listen()

        if not user:
            continue

        if "exit" in user.lower():
            speak("Goodbye")
            break

        # 🔥 Try command first
        command_response = execute_command(user)

        if command_response:
            speak(command_response)
        else:
            reply = ask_jarvis(user)
            speak(reply)

if __name__ == "__main__":
    run()