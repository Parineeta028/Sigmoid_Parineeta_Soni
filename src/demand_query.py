
import re
import joblib
import pandas as pd
from pathlib import Path
from feature_engineering import prepare_features
from fleet_capacity import estimate_bikes_needed

ROOT = Path(__file__).resolve().parent.parent

model = joblib.load(ROOT / "models" / "bike_demand_model.pkl")
hour_df = pd.read_csv(ROOT / "data" / "raw" / "hour.csv")

def extract_hour(question):
    question = question.lower()

    match = re.search(r'(\d{1,2})\s*(am|pm)', question)

    if match:
        hour = int(match.group(1))
        period = match.group(2)

        if hour < 1 or hour > 12:
            raise ValueError("Invalid hour.")

        if period == 'am':
            return 0 if hour == 12 else hour

        return 12 if hour == 12 else hour + 12

    match = re.search(r'\b(?:at|hour)\s*(\d{1,2})\b', question)

    if match:
        hour = int(match.group(1))

        if 0 <= hour <= 23:
            return hour

    raise ValueError("Please specify an hour, e.g. 8 AM or 17.")

def answer_demand_question(question):
    hour = extract_hour(question)

    data = hour_df[hour_df['hr'] == hour].copy()

    if 'weekend' in question.lower() or 'non-working day' in question.lower():
        data = data[data['workingday'] == 0]

    elif 'working day' in question.lower():
        data = data[data['workingday'] == 1]

    if data.empty:
        return "No matching historical records found."

    model_data = prepare_features(data)
    X = model_data.drop(columns=['cnt'])

    predictions = model.predict(X)

    expected_demand = predictions.mean()
    capacity = estimate_bikes_needed(
    predicted_rentals_per_hour=expected_demand,
    average_trip_minutes=30,
    safety_buffer=0.15
    )

    return (
    f"Expected demand at {hour}:00 is approximately "
    f"{expected_demand:.0f} rentals per hour.\n"
    f"Estimated simultaneously occupied bikes: "
    f"{capacity['estimated_occupied_bikes']}.\n"
    f"Estimated bikes required with a 15% safety buffer: "
    f"{capacity['estimated_bikes_required']}.\n"
    f"Assumption: Average trip duration is 30 minutes."
    )

if __name__ == "__main__":
    print("Bike Sharing Demand Assistant")
    print("Ask a question about hourly bike demand.")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYou: ")

        if question.lower() == 'exit':
            break

        try:
            print("Assistant:", answer_demand_question(question))
        except ValueError as error:
            print("Assistant:", error)
