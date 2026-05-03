import os
import pyodbc
from dotenv import load_dotenv
from anthropic import Anthropic

# 1. Load the environment
load_dotenv()

def test_anthropic():
    print("--- 🧠 Testing Anthropic API ---")
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ Error: ANTHROPIC_API_KEY not found in .env")
        return False
    
    try:
        client = Anthropic(api_key=api_key)
        # Just a tiny "Hello" to verify the key works
        message = client.messages.create(
            max_tokens=10,
            messages=[{"role": "user", "content": "Ping"}],
            model="claude-sonnet-4-6",
        )
        print(f"✅ Success: Received '{message.content[0].text}' from Claude.")
        return True
    except Exception as e:
        print(f"❌ Anthropic Error: {e}")
        return False

def test_sql_server():
    print("\n--- 🗄️ Testing SQL Server Connection ---")
    
    # Standard connection string for local dev
    # NOTE: Driver={ODBC Driver 18 for SQL Server} is the 2026 standard.
    # If it fails, check your 'pyodbc.drivers()' list.
    conn_str = (
        "Driver={ODBC Driver 18 for SQL Server};"
        "Server=localhost\\SQLEXPRESS;"
        "Database=project-blancan;"
        "Trusted_Connection=yes;"
        "Encrypt=no;" # Important for local dev without SSL setup
        "TrustServerCertificate=yes;"
    )

    try:
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION")
        row = cursor.fetchone()
        print(f"✅ Success: Connected to {row[0][:50]}...")
        conn.close()
        return True
    except Exception as e:
        print(f"❌ SQL Error: {e}")
        print("\n💡 TIP: Run 'python -c \"import pyodbc; print(pyodbc.drivers())\"' to see available drivers.")
        return False

if __name__ == "__main__":
    a_ok = test_anthropic()
    s_ok = test_sql_server()
    
    if a_ok and s_ok:
        print("\n🚀 ALL SYSTEMS GO. Your weekend sprint is cleared for takeoff.")
    else:
        print("\n⚠️ SYSTEM CHECK FAILED. Fix the errors above before starting graph.py.")