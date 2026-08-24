import os
from langchain_community.utilities import SQLDatabase
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# Global singletons
db: SQLDatabase = None
llm: ChatGoogleGenerativeAI = None
schema_info: str = ""
graph_app = None

def init_globals():
    global db, llm, schema_info
    
    default_db_path = "sqlite:///../synthio.db" if os.path.exists("../synthio.db") else "sqlite:///synthio.db"
    db_uri = os.environ.get("DATABASE_URL", default_db_path)
    print(f"Connecting to database at {db_uri}...")
    
    # Optimize: Disable sample rows to shrink the schema context sent to the LLM, making generate_sql faster
    db = SQLDatabase.from_uri(db_uri, sample_rows_in_table_info=0)
    
    if not os.environ.get("GEMINI_API_KEY"):
        raise RuntimeError("GEMINI_API_KEY not found in environment.")

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    print("Extracting schema...")
    schema_info = db.get_table_info()
