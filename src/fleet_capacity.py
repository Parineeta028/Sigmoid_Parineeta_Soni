
import math

def estimate_bikes_needed(
    predicted_rentals_per_hour,
    average_trip_minutes=30,
    safety_buffer=0.15
):
    if predicted_rentals_per_hour < 0:
        raise ValueError("Predicted demand cannot be negative.")

    if average_trip_minutes <= 0:
        raise ValueError("Trip duration must be positive.")

    if safety_buffer < 0:
        raise ValueError("Safety buffer cannot be negative.")

    occupied_bikes = (
        predicted_rentals_per_hour * average_trip_minutes / 60
    )

    required_bikes = math.ceil(
        occupied_bikes * (1 + safety_buffer)
    )

    return {
        "predicted_rentals_per_hour": predicted_rentals_per_hour,
        "average_trip_minutes": average_trip_minutes,
        "estimated_occupied_bikes": math.ceil(occupied_bikes),
        "safety_buffer": safety_buffer,
        "estimated_bikes_required": required_bikes
    }
