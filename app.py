from flask import Flask, render_template
from supabase import create_client

app = Flask(__name__)

url = "https://rayhcxrmpsuqjuztwkpr.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InJheWhjeHJtcHN1cWp1enR3a3ByIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODQxNjIxNDgsImV4cCI6MjA5OTczODE0OH0.Mi0smyqDbK8-2vo_yFNwnvprIdFbhJxdw5uVG4vy-nQ"

supabase = create_client(url, key)

@app.route('/')
def home():

    response = (
        supabase
        .table("temperature_readings")
        .select("*")
        .execute()
    )

    records = response.data

    latest_temp = records[-1]["temperature"] if records else 0
    latest_time = records[-1]["timestamp"] if records else "N/A"

    temperatures = [row["temperature"] for row in records]

    avg_temp = round(sum(temperatures) / len(temperatures), 2) if temperatures else 0
    max_temp = max(temperatures) if temperatures else 0
    min_temp = min(temperatures) if temperatures else 0

    max_record = next((r for r in records if r["temperature"] == max_temp), None)
    min_record = next((r for r in records if r["temperature"] == min_temp), None)

    labels = [row["time"] for row in records]

    return render_template(
        "index.html",
        records=records,
        labels=labels,
        temperatures=temperatures,
        latest_temp=latest_temp,
        latest_time=latest_time,
        avg_temp=avg_temp,
        max_temp=max_temp,
        min_temp=min_temp,
        max_record=max_record,
        min_record=min_record
    )

if __name__ == "__main__":
    app.run(debug=True)