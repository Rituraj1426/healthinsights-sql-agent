# 🏥 HealthInsights AI: Generative AI Text-to-SQL Agent

## 📌 Overview
This project is a custom Generative AI Text-to-SQL agent built using **LangChain** and **Azure OpenAI (GPT-4o)**. It acts as a bridge between natural language and structured relational data, allowing users to query a massive healthcare database (over 1 million COVID-19 patient records) using plain English.

## 🚀 Key Features
* **Natural Language to SQL:** Translates plain English questions into complex SQL queries (`WHERE`, `GROUP BY`, `AVG()`, etc.) on the fly.
* **Big Data Handling:** Successfully queries a local MySQL database containing 1M+ rows. Bypassed traditional slow SQL UI import limits by writing a custom Python/Pandas script for rapid bulk-ingestion.
* **Enterprise-Grade Security:** Utilizes `.env` files for secure API key storage and URL-encoding (`urllib.parse.quote_plus`) to safely handle complex database credentials without breaking connection strings.
* **Autonomous Agent:** Uses LangChain's SQL Agent toolkit to autonomously inspect the database schema, formulate the query, execute it, check for errors, and return a human-readable answer.

## 🛠️ Tech Stack
* **AI Model:** Azure OpenAI (GPT-4o)
* **Orchestration:** LangChain
* **Database:** MySQL
* **Language:** Python
* **Data Engineering:** Pandas (`to_sql` for fast data ingestion)

## 📂 Project Structure
* `HealthSQL.py`: The core LangChain agent script that orchestrates the LLM and the database tool.
* `import_data.py`: A Python script used to efficiently bulk-insert the massive raw dataset into the MySQL database.
* `.gitignore`: Configured to ensure sensitive `.env` credentials and massive `.csv` files are kept out of version control.

## 💡 How It Works
1. **User Input:** *"What is the average age of female patients who were admitted to the ICU and had pneumonia?"*
2. **LangChain Orchestration:** The agent reads the database schema and passes the context to GPT-4o.
3. **SQL Generation:** GPT-4o writes the exact SQL query required.
4. **Execution & Translation:** LangChain runs the query against the local MySQL database, retrieves the numerical result, and formulates a polished, human-readable response for the user.

*Note: The actual 1M+ row COVID-19 dataset and `.env` configuration files are intentionally excluded from this repository for security and storage optimization.*
