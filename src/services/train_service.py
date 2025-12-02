from typing import List
from src.models.train import Train
from src.services.json_db import JsonDB

class TrainService:
    def __init__(self, db: JsonDB):
        self.db = db

    def list_trains(self, source: str = None, destination: str = None) -> List[Train]:
        data = self.db.read("trains")
        trains = [Train.from_dict(d) for d in data]
        if source:
            trains = [t for t in trains if t.source.lower() == source.lower()]
        if destination:
            trains = [t for t in trains if t.destination.lower() == destination.lower()]
        return trains

    def get_train(self, train_id: str):
        d = self.db.find_by_id("trains", train_id)
        return Train.from_dict(d) if d else None

    def search_by_route(self, source: str, destination: str):
        return [t for t in self.list_trains() if t.source.lower() == source.lower() and t.destination.lower() == destination.lower()]

    def check_seat_availability(self, train_id: str, travel_date: str):
        train = self.get_train(train_id)
        if not train:
            return {}
        total = sum(c.total_seats for c in train.coaches)
        bookings = [b for b in self.db.read("bookings") if b.get("train_id")==train_id and b.get("travel_date")==travel_date and b.get("status")=="CONFIRMED"]
        booked_count = sum(len(b.get("seats", [])) for b in bookings)
        return {"total": total, "booked": booked_count, "available": max(0, total - booked_count)}
