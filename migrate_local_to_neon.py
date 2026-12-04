
import sqlite3
from datetime import datetime
from pathlib import Path

from sqlalchemy import text
from backend.database import engine


# Local SQLite database
DB_PATH = Path(__file__).resolve().parent / "enterprise_ai.db"


def convert_datetime(value):
    if value is None or isinstance(value, datetime):
        return value
    return datetime.fromisoformat(value)


def get_local_rows(cursor, table):
    cursor.execute(f"SELECT * FROM {table}")
    return [dict(row) for row in cursor.fetchall()]


def migrate():
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Local database not found: {DB_PATH}")

    source = sqlite3.connect(
        f"file:{DB_PATH.as_posix()}?mode=ro",
        uri=True
    )
    source.row_factory = sqlite3.Row

    counts = {
        "users_imported": 0,
        "users_existing": 0,
        "agents_imported": 0,
        "agents_skipped": 0,
        "workflows_imported": 0,
        "workflows_skipped": 0,
        "tasks_imported": 0,
        "tasks_skipped": 0,
        "executions_imported": 0,
        "executions_skipped": 0,
    }

    try:
        local_users = get_local_rows(source.cursor(), "users")
        local_agents = get_local_rows(source.cursor(), "agents")
        local_workflows = get_local_rows(source.cursor(), "workflows")
        local_tasks = get_local_rows(source.cursor(), "tasks")
        local_executions = get_local_rows(source.cursor(), "executions")

        user_map = {}
        workflow_map = {}
        task_map = {}

        # All cloud inserts happen in one transaction.
        with engine.begin() as conn:

            # 1. Migrate users, preserving existing Neon passwords.
            for user in local_users:
                email = user["email"]

                existing = conn.execute(
                    text("SELECT id FROM users WHERE email = :email"),
                    {"email": email}
                ).first()

                if existing:
                    user_map[user["id"]] = existing.id
                    counts["users_existing"] += 1
                else:
                    new_id = conn.execute(
                        text("""
                            INSERT INTO users
                                (full_name, email, hashed_password, created_at)
                            VALUES
                                (:full_name, :email, :hashed_password, :created_at)
                            RETURNING id
                        """),
                        {
                            "full_name": user["full_name"],
                            "email": email,
                            "hashed_password": user["hashed_password"],
                            "created_at": convert_datetime(user["created_at"]),
                        }
                    ).scalar_one()

                    user_map[user["id"]] = new_id
                    counts["users_imported"] += 1

            # 2. Migrate agents.
            for agent in local_agents:
                owner_id = user_map.get(agent["owner_id"])

                if owner_id is None:
                    raise ValueError(
                        f"Owner mapping missing for agent: {agent['name']}"
                    )

                existing = conn.execute(
                    text("""
                        SELECT id FROM agents
                        WHERE name = :name AND owner_id = :owner_id
                    """),
                    {"name": agent["name"], "owner_id": owner_id}
                ).first()

                if existing:
                    counts["agents_skipped"] += 1
                else:
                    conn.execute(
                        text("""
                            INSERT INTO agents
                                (name, description, agent_type, status, owner_id, created_at)
                            VALUES
                                (:name, :description, :agent_type, :status, :owner_id, :created_at)
                        """),
                        {
                            "name": agent["name"],
                            "description": agent["description"],
                            "agent_type": agent["agent_type"],
                            "status": agent["status"],
                            "owner_id": owner_id,
                            "created_at": convert_datetime(agent["created_at"]),
                        }
                    )
                    counts["agents_imported"] += 1

            # 3. Migrate workflows and create old-to-new ID mapping.
            for workflow in local_workflows:
                owner_id = user_map.get(workflow["owner_id"])

                if owner_id is None:
                    raise ValueError("Workflow owner mapping missing")

                existing = conn.execute(
                    text("""
                        SELECT id FROM workflows
                        WHERE name = :name AND owner_id = :owner_id
                    """),
                    {
                        "name": workflow["name"],
                        "owner_id": owner_id
                    }
                ).first()

                if existing:
                    new_id = existing.id
                    counts["workflows_skipped"] += 1
                else:
                    new_id = conn.execute(
                        text("""
                            INSERT INTO workflows
                                (name, description, status, owner_id, created_at)
                            VALUES
                                (:name, :description, :status, :owner_id, :created_at)
                            RETURNING id
                        """),
                        {
                            "name": workflow["name"],
                            "description": workflow["description"],
                            "status": workflow["status"],
                            "owner_id": owner_id,
                            "created_at": convert_datetime(workflow["created_at"]),
                        }
                    ).scalar_one()
                    counts["workflows_imported"] += 1

                workflow_map[workflow["id"]] = new_id

            # 4. Migrate tasks and create task ID mapping.
            for task in local_tasks:
                owner_id = user_map.get(task["owner_id"])
                workflow_id = workflow_map.get(task["workflow_id"])

                if owner_id is None or workflow_id is None:
                    raise ValueError(
                        f"Task owner/workflow mapping missing: {task['title']}"
                    )

                existing = conn.execute(
                    text("""
                        SELECT id FROM tasks
                        WHERE title = :title
                          AND owner_id = :owner_id
                          AND workflow_id = :workflow_id
                    """),
                    {
                        "title": task["title"],
                        "owner_id": owner_id,
                        "workflow_id": workflow_id,
                    }
                ).first()

                if existing:
                    new_id = existing.id
                    counts["tasks_skipped"] += 1
                else:
                    new_id = conn.execute(
                        text("""
                            INSERT INTO tasks
                                (title, description, status, priority,
                                 workflow_id, owner_id, created_at)
                            VALUES
                                (:title, :description, :status, :priority,
                                 :workflow_id, :owner_id, :created_at)
                            RETURNING id
                        """),
                        {
                            "title": task["title"],
                            "description": task["description"],
                            "status": task["status"],
                            "priority": task["priority"],
                            "workflow_id": workflow_id,
                            "owner_id": owner_id,
                            "created_at": convert_datetime(task["created_at"]),
                        }
                    ).scalar_one()
                    counts["tasks_imported"] += 1

                task_map[task["id"]] = new_id

            # 5. Migrate executions.
            for execution in local_executions:
                owner_id = user_map.get(execution["owner_id"])
                task_id = task_map.get(execution["task_id"])

                if owner_id is None or task_id is None:
                    raise ValueError("Execution owner/task mapping missing")

                created_at = convert_datetime(execution["created_at"])

                existing = conn.execute(
                    text("""
                        SELECT id FROM executions
                        WHERE task_id = :task_id
                          AND owner_id = :owner_id
                          AND status = :status
                          AND created_at = :created_at
                    """),
                    {
                        "task_id": task_id,
                        "owner_id": owner_id,
                        "status": execution["status"],
                        "created_at": created_at,
                    }
                ).first()

                if existing:
                    counts["executions_skipped"] += 1
                else:
                    conn.execute(
                        text("""
                            INSERT INTO executions
                                (task_id, owner_id, status, result,
                                 error_message, started_at, completed_at, created_at)
                            VALUES
                                (:task_id, :owner_id, :status, :result,
                                 :error_message, :started_at, :completed_at, :created_at)
                        """),
                        {
                            "task_id": task_id,
                            "owner_id": owner_id,
                            "status": execution["status"],
                            "result": execution["result"],
                            "error_message": execution["error_message"],
                            "started_at": convert_datetime(execution["started_at"]),
                            "completed_at": convert_datetime(execution["completed_at"]),
                            "created_at": created_at,
                        }
                    )
                    counts["executions_imported"] += 1

        # Transaction committed successfully.
        print("\nMigration completed successfully!")
        print("-----------------------------------")
        for key, value in counts.items():
            print(f"{key}: {value}")

    finally:
        source.close()


if __name__ == "__main__":
    try:
        migrate()
    except Exception as error:
        print("\nMigration failed. Database transaction was rolled back.")
        print("Error:", str(error))
