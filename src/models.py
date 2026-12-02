
from dataclasses import dataclass


@dataclass
class Parcel:
    parcel_id: str
    destination: int
    weight: float
    value: int
    priority_tier: int
    deadline_hours: float


@dataclass
class Location:
    location_id: int
    name: str
