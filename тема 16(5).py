class Reader:
    def __init__(self, reader_id: int, name: str):
        self.reader_id = reader_id
        self.name = name
        self.active_loans = []
        self.is_blocked = False

    def can_borrow(self) -> bool:
        return not self.is_blocked and len(self.active_loans) < 3