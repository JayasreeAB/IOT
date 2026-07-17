from supabase import create_client
from datetime import datetime
import random
import time

url = "https://rayhcxrmpsuqjuztwkpr.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJheWhjeHJtcHN1cWp1enR3a3ByIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODQxNjIxNDgsImV4cCI6MjA5OTczODE0OH0.Mi0smyqDbK8-2vo_yFNwnvprIdFbhJxdw5uVG4vy-nQ"

supabase = create_client(url, key)

while True:

    temp = round(random.uniform(20, 40), 1)

    now = datetime.now()

    data = {
        "temperature": temp,
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "timestamp": now.strftime("%Y-%m-%d %H:%M:%S")
    }

    supabase.table("temperature_readings").insert(data).execute()

    print(
        f"Temperature: {temp}°C | "
        f"Time: {data['timestamp']} | "
        f"Uploaded Successfully"
    )

    time.sleep(5)