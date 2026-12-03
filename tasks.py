import logging

from config import BASE_URL
from api import make_request


def get_task(task_id):
    url = f"{BASE_URL}/posts/{task_id}"

    logging.info(f"Retrieving task {task_id}")

    result = make_request("GET", url)

    logging.info(f"Task {task_id} retrieved successfully")

    return result


# ---------------- CREATE TASK ----------------

def create_task(user_id, title, body):
    url = f"{BASE_URL}/posts"

    logging.info(f"Creating task: {title}")

    data = {
        "title": title,
        "userId": user_id,
        "body": body
    }

    result = make_request("POST", url, data)

    logging.info(f"Task {title} created successfully")

    return result


# ---------------- UPDATE TASK (PATCH) ----------------

def update_task(task_id, title):
    url = f"{BASE_URL}/posts/{task_id}"

    logging.info(f"Updating task {task_id}")

    data = {
        "title": title
    }

    result = make_request("PATCH", url, data)

    logging.info(f"Task {task_id} updated successfully")

    return result


# ---------------- REPLACE TASK (PUT) ----------------

def replace_task(task_id, title, body, user_id):
    url = f"{BASE_URL}/posts/{task_id}"

    logging.info(f"Replacing task {task_id}")

    data = {
        "title": title,
        "body": body,
        "userId": user_id
    }

    result = make_request("PUT", url, data)

    logging.info(f"Task {task_id} replaced successfully")

    return result


# ---------------- DELETE TASK ----------------

def delete_task(task_id):
    url = f"{BASE_URL}/posts/{task_id}"

    logging.info(f"Deleting task {task_id}")

    result = make_request(
        "DELETE",
        url,
        return_status=True
    )

    logging.info(f"Task {task_id} deleted successfully")

    return result
