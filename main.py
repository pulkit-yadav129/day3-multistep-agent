from agent import run_agent

def main():
    while True:
        user_input = input("\nEnter query (or 'exit'): ")

        if user_input.lower() == "exit":
            break

        result = run_agent(user_input)
        print(result)

if __name__ == "__main__":
    main()