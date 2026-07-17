from supabase import create_client
from datetime import datetime
import random
import time

url = "FILL_YOUR_OWN_URL"
key = "FILL_YOUR_OWN_KEY"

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
