import os
import urllib.parse
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_openai import AzureChatOpenAI
from langchain_community.agent_toolkits import create_sql_agent

# 1. Loaded the hidden secrets from the .env file
load_dotenv()

# 2. Setup the Azure AI Foundry Credentials securely
os.environ["AZURE_OPENAI_API_KEY"] = os.getenv("AZURE_OPENAI_API_KEY") 
os.environ["AZURE_OPENAI_ENDPOINT"] = "https://healthinsights-sql-agen-resource.cognitiveservices.azure.com/"
os.environ["AZURE_OPENAI_API_VERSION"] = "2024-12-01-preview" 

# 3. Initialize the Azure LLM
llm = AzureChatOpenAI(
    azure_deployment="gpt-4o", 
    api_version="2024-12-01-preview", 
    temperature=0 
)

# 4. Connected to Database Safely
# This will automatically encodes complex password (the @ and # symbols)
raw_password = os.getenv("MYSQL_PASSWORD")
encoded_password = urllib.parse.quote_plus(raw_password)

mysql_uri = f"mysql+pymysql://root:{encoded_password}@localhost:3306/CovidDB"
db = SQLDatabase.from_uri(mysql_uri)

# 5. Created the AI SQL Agent
agent_executor = create_sql_agent(
    llm=llm,
    db=db,
    agent_type="openai-tools",
    verbose=True 
)

# 6. Test the Bot Interactive Chat Loop
print("\n" + "="*50)
print(" 🏥 HealthInsights AI is ready! (Type 'exit' to quit)")
print("="*50 + "\n")

while True:
    # 1. Get the user's question from the terminal
    user_question = input("You: ")
    
    # 2. Check if the user wants to quit
    if user_question.lower() in ['exit', 'quit']:
        print("\nShutting down HealthInsights AI. Goodbye!")
        break
    
    # 3. Send the question to the AI Agent
    print("AI is thinking (and querying the database)...")
    try:
        response = agent_executor.invoke({"input": user_question})
        print(f"\n🤖 AI Answer: {response['output']}\n")
        print("-" * 50) # Just a visual divider
    except Exception as e:
        print(f"\n⚠️ The AI hit a snag: {e}\n")
