class Storage:
    def __init__(self):
        self.store = []

    def save(self, item):
        self.store.append(item)
        return len(self.store) - 1
