
import logging
import requests
logging.basicConfig(
    filename="studyhub.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
from tasks import (
    get_task,
    create_task,
    update_task,
    replace_task,
    delete_task
)

# ---------------- MAIN PROGRAM ----------------

if __name__ == "__main__":

    logging.info("StudyHub application started")

    print("StudyHub is running")

    # ---------------- MAIN MENU ----------------

    while True:

        print("\n--- STUDYHUB ---")
        print("1. Create task")
        print("2. View task")
        print("3. Update task")
        print("4. Replace task")
        print("5. Delete task")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:

            if choice == "1":

                title = input("Enter title: ")
                body = input("Enter description: ")
                user_id = int(input("Enter user ID: "))

                result = create_task(user_id, title, body)

                print("Task created!")
                print(result)

            elif choice == "2":

                task_id = int(input("Enter task ID: "))

                result = get_task(task_id)

                print("Task retrieved!")
                print(result)

            elif choice == "3":

                task_id = int(input("Enter task ID: "))
                title = input("Enter new title: ")

                result = update_task(task_id, title)

                print("Task updated!")
                print(result)

            elif choice == "4":

                task_id = int(input("Enter task ID: "))
                title = input("Enter new title: ")
                body = input("Enter new description: ")
                user_id = int(input("Enter user ID: "))

                result = replace_task(
                    task_id,
                    title,
                    body,
                    user_id
                )

                print("Task replaced!")
                print(result)

            elif choice == "5":

                task_id = int(input("Enter task ID: "))

                result = delete_task(task_id)

                print("Task deleted!")
                print("Status code:", result)

            elif choice == "6":

                print("Goodbye!")

                logging.info("StudyHub application stopped")

                break

            else:

                print("Invalid choice!")
        except ValueError as error:
            print("Please enter a valid number!")
            logging.warning(f"Invalid input: {error}")


        except requests.exceptions.HTTPError:

            print("HTTP error! Check the task ID.")

        except requests.exceptions.Timeout:

            print("Request timed out!")

        except requests.exceptions.RequestException:

            print("Network or API error!")
