import unittest
from pathlib import Path

from graph import DeliveryGraph
from algorithms import dijkstra
from algorithms import greedy_schedule, optimized_greedy
from benchmark import create_test_graph


class TestDeliverySystem(unittest.TestCase):

    def setUp(self):

        self.network = DeliveryGraph()

        filename = Path(__file__).with_name(
            "delivery_data.csv"
        )

        self.network.load_data(filename)

    # Test 1: Valid shortest path

    def test_01_valid_shortest_path(self):

        path, distance = dijkstra(
            self.network.graph, "A", "H"
        )

        self.assertEqual(
            path, ["A", "B", "D", "E", "G", "H"]
        )

        self.assertEqual(distance, 18)

    # Test 2: Valid delivery scheduling

    def test_02_valid_scheduling(self):

        schedule, route, distance = optimized_greedy(
            self.network.graph,
            "A",
            list("BCDEFGH")
        )

        self.assertEqual(len(schedule) - 1, 7)
        self.assertEqual(distance, 22)

    # Test 3: Invalid location

    def test_03_invalid_location(self):

        with self.assertRaises(ValueError):

            dijkstra(
                self.network.graph, "A", "Z"
            )

    # Test 4: Negative distance

    def test_04_negative_distance(self):

        with self.assertRaises(ValueError):

            self.network.add_road("A", "Z", -5)

    # Test 5: Same source and destination

    def test_05_same_location(self):

        path, distance = dijkstra(
            self.network.graph, "A", "A"
        )

        self.assertEqual(path, ["A"])
        self.assertEqual(distance, 0)

    # Test 6: Empty delivery list

    def test_06_empty_deliveries(self):

        schedule, route, distance = optimized_greedy(
            self.network.graph, "A", []
        )

        self.assertEqual(schedule, ["A"])
        self.assertEqual(route, ["A"])
        self.assertEqual(distance, 0)

    # Test 7: Disconnected graph

    def test_07_disconnected_graph(self):

        self.network.add_location("Z")

        path, distance = dijkstra(
            self.network.graph, "A", "Z"
        )

        self.assertEqual(path, [])
        self.assertEqual(distance, float("inf"))

    # Test 8: Unreachable delivery

    def test_08_unreachable_delivery(self):

        self.network.add_location("Z")

        with self.assertRaises(ValueError):

            optimized_greedy(
                self.network.graph, "A", ["Z"]
            )

    # Test 9: Varying graph sizes

    def test_09_varying_graph_sizes(self):

        for size in [10, 50, 100, 200, 500]:

            with self.subTest(size=size):

                network = create_test_graph(size)

                path, distance = dijkstra(
                    network.graph,
                    "0",
                    str(size - 1)
                )

                self.assertEqual(
                    distance, 2 * (size - 1)
                )

                self.assertEqual(len(path), size)

    # Test 10: Optimization correctness

    def test_10_optimization_correctness(self):

        deliveries = list("BCDEFGH")

        original = greedy_schedule(
            self.network.graph, "A", deliveries
        )

        optimized = optimized_greedy(
            self.network.graph, "A", deliveries
        )

        self.assertEqual(original, optimized)


if __name__ == "__main__":

    unittest.main(verbosity=2)