def classify_task_node(state):

    from backend.ai_ml.task_classifier import task_classifier

    task = state["task"]

    task_type = task_classifier.predict(task)

    return {
        "task_type": task_type,
        "status": "Task classified successfully"
    }


def execute_task_node(state):

    task = state["task"]
    task_type = state["task_type"]

    if task_type == "support":
        result = (
            f"Support task received: {task}. "
            "Ready for customer support processing."
        )

    elif task_type == "payment":
        result = (
            f"Payment task received: {task}. "
            "Ready for payment issue processing."
        )

    elif task_type == "technical":
        result = (
            f"Technical task received: {task}. "
            "Ready for technical issue processing."
        )

    elif task_type == "report":
        result = (
            f"Report task received: {task}. "
            "Ready for report generation."
        )

    elif task_type == "automation":
        result = (
            f"Automation task received: {task}. "
            "Ready for automation workflow processing."
        )

    else:
        result = "Unknown task category. Manual review required."

    return {
        "result": result,
        "status": "Task execution step completed"
    }