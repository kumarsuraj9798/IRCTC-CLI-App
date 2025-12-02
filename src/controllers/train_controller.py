from src.services.train_service import TrainService

class TrainController:
    def __init__(self, train_service: TrainService):
        self.train_service = train_service

    def show_all_trains(self):
        trains = self.train_service.list_trains()
        for t in trains:
            print(f"{t.id} | {t.number} | {t.name} | {t.source} -> {t.destination}")

    def search_flow(self):
        src = input("Source: ").strip()
        dst = input("Destination: ").strip()
        res = self.train_service.search_by_route(src, dst)
        if not res:
            print("No trains found")
            return
        for t in res:
            print(f"{t.id} | {t.number} | {t.name} | {t.source} -> {t.destination}")
