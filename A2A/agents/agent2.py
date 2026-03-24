def execute_task(task: str) -> str:
    print("\n[Agent 2] Received task:", task)

    if "add" in task:
        numbers = [int(word) for word in task.split() if word.isdigit()]
        result = sum(numbers)
        output = f"Result is {result}"
    else:
        output = "Task not understood"

    print("[Agent 2] Execution result:", output)
    return output