from supabase import create_client

url = "FILL_YOUR_OWN_URL"
key = "FILL_YOUR_OWN_KEY"

supabase = create_client(url, key)

data = {
    "temperature": 25.5,
    "date": "2026-07-16",
    "time": "21:30:00",
    "timestamp": "2026-07-16 21:30:00"
}

response = supabase.table("temperature_readings").insert(data).execute()

print("Record inserted successfully!")
print(response)
