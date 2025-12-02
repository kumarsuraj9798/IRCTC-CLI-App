from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Coach:
    coach_id: str
    coach_type: str
    total_seats: int

    def to_dict(self):
        return {
            "coach_id": self.coach_id,
            "coach_type": self.coach_type,
            "total_seats": self.total_seats
        }

    @staticmethod
    def from_dict(d):
        return Coach(d["coach_id"], d["coach_type"], d["total_seats"])

@dataclass
class ScheduleEntry:
    station: str
    arrival: Optional[str]
    departure: Optional[str]
    day_offset: int

    def to_dict(self):
        return {"station": self.station, "arrival": self.arrival, "departure": self.departure, "day_offset": self.day_offset}

    @staticmethod
    def from_dict(d):
        return ScheduleEntry(d["station"], d.get("arrival"), d.get("departure"), d.get("day_offset", 0))

@dataclass
class Train:
    id: str
    number: str
    name: str
    source: str
    destination: str
    schedule: List[ScheduleEntry]
    coaches: List[Coach]

    @staticmethod
    def from_dict(d: dict) -> "Train":
        return Train(
            id=d["id"],
            number=d["number"],
            name=d["name"],
            source=d["source"],
            destination=d["destination"],
            schedule=[ScheduleEntry.from_dict(s) for s in d.get("schedule", [])],
            coaches=[Coach.from_dict(c) for c in d.get("coaches", [])]
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "number": self.number,
            "name": self.name,
            "source": self.source,
            "destination": self.destination,
            "schedule": [s.to_dict() for s in self.schedule],
            "coaches": [c.to_dict() for c in self.coaches],
        }
