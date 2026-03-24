from agents.agent1 import generate_task
from agents.agent2 import execute_task

def run_a2a():
    user_input = "Give me a task"

    task = generate_task(user_input)

    result = execute_task(task)

    print(result)

if __name__ == "__main__":
    run_a2a()