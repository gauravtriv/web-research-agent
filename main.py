from browser_agent import run_browser_agent


while True:

    user_input = input("\nYou: ")

    if user_input.lower() in {
        "quit",
        "exit"
    }:
        break

    answer = run_browser_agent(user_input)


    print("\nAssistant: ")
    print(answer)