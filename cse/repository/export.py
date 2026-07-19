import json

class Exporter:
    def export(self, data, filename="export.json"):
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        return filename
