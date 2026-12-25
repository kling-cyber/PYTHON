# Session 17 custom module
import math

def calculate_fare(distance_km, waiting_minutes=0):
    if distance_km < 0 or waiting_minutes < 0:
        raise ValueError('Distance and waiting time cannot be negative')
    fare = 25 + max(0,distance_km-1.5)*13 + waiting_minutes
    return math.ceil(fare)

def night_fare(distance_km, start_hour):
    base = calculate_fare(distance_km)
    if start_hour < 5 or start_hour >= 22:
        return math.ceil(base*1.25)
    return base
