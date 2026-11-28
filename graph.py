import csv
from pathlib import Path
import math


class DeliveryGraph:

    def __init__(self):
        self.graph = {}

    def add_location(self, location):
        if location not in self.graph:
            self.graph[location] = []

    def add_road(self, source, destination, distance):

        if not math.isfinite(distance) or distance <= 0:
            raise ValueError("Distance must be positive and finite")

        self.add_location(source)
        self.add_location(destination)

        self.graph[source].append((destination, distance))
        self.graph[destination].append((source, distance))

    def load_data(self, filename):

        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                source = row["source"]
                destination = row["destination"]
                distance = float(row["distance"])

                self.add_road(source, destination, distance)

    def display_graph(self):

        print("\nDELIVERY NETWORK")
        print("-" * 40)

        for location, roads in self.graph.items():
            print(location, ":", roads)

    def total_locations(self):
        return len(self.graph)

    def total_roads(self):
        return sum(len(roads) for roads in self.graph.values()) // 2


if __name__ == "__main__":

    network = DeliveryGraph()

    filename = Path(__file__).with_name("delivery_data.csv")

    network.load_data(filename)
    network.display_graph()

    print("\nTotal Locations:", network.total_locations())
    print("Total Roads:", network.total_roads())