from dotenv import load_dotenv
load_dotenv(override=True)

import os
from sqlalchemy import create_engine, text
from langchain.chat_models import init_chat_model
from langfuse import get_client


def check_database():
    engine = create_engine(os.environ["DATABASE_URL_ADMIN"], connect_args={"connect_timeout": 10})
    with engine.connect() as conn:
        return conn.execute(text("SELECT current_database()")).scalar()


def check_claude():
    model = init_chat_model("anthropic:claude-sonnet-5-6", max_tokens=200)
    return model.invoke("Reply with the single word: ready").text


def check_langfuse():
    if not get_client().auth_check():
        raise RuntimeError("keys or base URL rejected")
    return "keys accepted"


for name, check in [("Database", check_database), ("Claude", check_claude), ("Langfuse", check_langfuse)]:
    try:
        print(f"OK    {name}: {check()}")
    except Exception as e:
        print(f"FAIL  {name}: {type(e).__name__}: {str(e)[:300]}")