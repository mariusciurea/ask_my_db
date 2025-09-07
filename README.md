# Ask My DB

**Ask My DB** is a Python project that enables natural language interaction with a database.  
It uses specialized agents (ADK framework) to transform user prompts into SQL queries, execute them, and return results.

---

## 🚀 Features

- **Prompt-to-SQL Agent**: Converts natural language user input into valid SQL queries.
- **Query Execution**: Executes SQL queries on the database and returns results.
- **Modular Agent Architecture**: Organized into sub-agents for better scalability and maintainability.
- **Configurable**: Environment variables are stored in `.env` for secure and flexible configuration.

---

## 📂 Project Structure
```
ask_my_db/
│── query_agent/ # Main query agent
│ │── sub_agents/ # Sub-agents used by query_agent
│ │ │── prompt_to_sql_agent/
│ │ │ ├── init.py
│ │ │ ├── agent.py # Logic for handling prompt-to-SQL conversions
│ │ │ ├── prompt.py # Defines the prompt template for SQL generation
│ │ │
│ │ ├── init.py
│ │ ├── agent.py # Parent agent orchestrating sub-agents
│ │ ├── prompt.py
│ │
│ ├── init.py
│
│── tools/ # Utility functions and tools
│ ├── init.py
│ ├── execute_queries.py # Executes SQL queries on the target database
│
│── .env # Environment configuration (DB credentials, API keys, etc.)
│── .gitignore # Git ignore rules
│── Cars Datasets 2025.csv # Dataset used to populate db
│── README.md # Project documentation
│── requirements.txt # Python dependencies
│── SQL_syntax_to_create_db_and_table # Example SQL schema to set up the database
```

## ⚙️ Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/mariusciurea/ask_my_db.git
   cd ask_my_db
    ```
   
2. Create and activate a virtual environment:

    ```bash
    python -m venv .venv
    source .venv/bin/activate   # On Linux/Mac
    .venv\Scripts\activate      # On Windows
    ```

3. Install dependencies:

    ```bash
    pip install -r requirements.txt
    ```

4. Configure environment variables in .env:

    ```env
    GOOGLE_GENAI_USE_VERTEXAI=False
    GOOGLE_API_KEY=your google api key
    ```

## ▶️ Usage

1. Ensure your database is running and created using the script provided in
`SQL_syntax_to_create_db_and_table` and the csv dataset `Cars Datasets 2025.csv`

2. Run your query agent:
    ```bash
      adk run . # run in terminal - fist go to the root agent package and execute the command there
      adk web   # run the web server provided by ADK
    ```

3. Enter natural language prompts (e.g., "Show me all students with grade higher than 8")
and the system will:
    * Convert it to SQL via `prompt_to_sql_agent`.

    * Execute the query using `tools/execute_queries.py`.

    * Return the result.

## 🛠️ Development
    
* Extend `prompt_to_sql_agent/prompt.py` to improve SQL generation templates.
* Add more sub-agents under `query_agent/sub_agents/` for new functionalities (e.g., save to file, analytics).
* Improve error handling in `tools/execute_queries.py`.
* Develop the frontend for the app