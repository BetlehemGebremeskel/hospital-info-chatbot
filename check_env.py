import os
from dotenv import load_dotenv

# Load variables from .env in this folder
load_dotenv()

print("SUPABASE_URL:", os.getenv("SUPABASE_URL"))
print("SUPABASE_KEY exists?", bool(os.getenv("SUPABASE_KEY")))
