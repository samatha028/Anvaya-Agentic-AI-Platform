def classify_task_node(state):

    from backend.ai_ml.task_classifier import task_classifier

    task = state["task"]

    task_type = task_classifier.predict(task)

    return {
        "task_type": task_type,
        "status": "Task classified successfully"
    }


def execute_task_node(state):

    task_type = state["task_type"]

    result = (
        f"Task identified as '{task_type}'. "
        "Ready for the next processing step."
    )

    return {
        "result": result,
        "status": "Task processing completed"
    }