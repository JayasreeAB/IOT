from supabase import create_client

url = "https://rayhcxrmpsuqjuztwkpr.supabase.co"

key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJheWhjeHJtcHN1cWp1enR3a3ByIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODQxNjIxNDgsImV4cCI6MjA5OTczODE0OH0.Mi0smyqDbK8-2vo_yFNwnvprIdFbhJxdw5uVG4vy-nQ"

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