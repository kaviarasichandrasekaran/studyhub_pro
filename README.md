\# StudyHub



StudyHub is a student productivity application designed to help students organize and manage their daily tasks. It allows students to create, view, update, and delete tasks while keeping track of their daily activities and progress.



The goal of StudyHub is to make daily study planning easier and help students stay organized and productive.



\## Features



\- Create new study tasks

\- View existing tasks

\- Update task titles

\- Replace task details

\- Delete tasks

\- Handle API errors and exceptions

\- Log application activities and errors



\## Technologies Used



\- \*\*Python\*\* – Core programming language

\- \*\*Requests\*\* – Making HTTP API requests

\- \*\*JSONPlaceholder API\*\* – Simulating task data and CRUD operations

\- \*\*python-dotenv\*\* – Managing environment variables

\- \*\*Logging\*\* – Recording application activities and errors

\- \*\*Git \& GitHub\*\* – Version control and project hosting

\## Project Structure



studyhub/

│

├── main.py           # Main application and menu

├── tasks.py          # CRUD task operations

├── api.py            # API request handling

├── config.py         # Environment configuration

├── requirements.txt  # Project dependencies

├── .gitignore        # Files excluded from Git

└── README.md         # Project documentation

\## Installation and Setup



\### 1. Clone the repository



git clone https://github.com/kaviarasichandrasekaran/studyhub\_pro.git



\### 2. Navigate to the project folder



cd studyhub\_pro



\### 3. Create a virtual environment



python -m venv venv



\### 4. Activate the virtual environment



Windows:



venv\\Scripts\\activate



\### 5. Install dependencies



pip install -r requirements.txt



\### 6. Configure environment variables



Create a `.env` file in the project folder and add:



API\_BASE\_URL=https://jsonplaceholder.typicode.com



\### 7. Run the application



python main.pys

\## Future Improvements



\- Add daily study progress tracking

\- Integrate an SQL database for permanent data storage

\- Build a REST API using FastAPI

\- Add user registration and authentication

\- Develop an AI-powered study assistant

\- Deploy the application to the cloud

