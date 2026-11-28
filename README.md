# Smart Delivery Route Optimization System

## Project Overview

The Smart Delivery Route Optimization System is a Data Structures and Algorithms capstone project designed to calculate shortest delivery routes and generate efficient delivery schedules using graph-based algorithms.

## Objectives

- Represent delivery locations and roads using graphs.
- Calculate shortest paths using Dijkstra's algorithm.
- Generate efficient delivery schedules using a greedy approach.
- Improve scheduling performance through algorithm optimization.
- Analyze time complexity, space complexity and scalability.
- Validate system correctness through automated testing.

## Data Structures Used

- Graph: Adjacency list representation of delivery networks.
- Priority Queue: Min-heap for shortest path computation.
- Lists: Storage of routes and delivery sequences.
- Hashing: Dictionaries for location lookup and distance tracking.
- Sets: Management of pending deliveries.

## Algorithms Used

- Dijkstra's Shortest Path Algorithm
- Greedy Delivery Scheduling
- Optimized Greedy Delivery Scheduling

## Technologies Used

- Python
- Streamlit
- NetworkX
- Matplotlib
- Pandas
- Unittest

## Project Structure

| File | Description |
|---|---|
| app.py | Interactive application |
| graph.py | Graph implementation |
| algorithms.py | Shortest path and scheduling algorithms |
| benchmark.py | Performance comparison |
| test_cases.py | Automated test cases |
| delivery_data.csv | Delivery network dataset |
| benchmark_results.csv | Baseline benchmark results |
| optimization_results.csv | Optimization results |
| performance_comparison.png | Performance comparison chart |
| requirements.txt | Required Python libraries |
| screenshots/ | Project screenshots |
| README.md | Project documentation |

## Installation and Execution

1. Download or clone the project repository.
2. Open the project folder in VS Code.
3. Install the required libraries:

`python -m pip install -r requirements.txt`

4. Launch the application:

`python -m streamlit run app.py`

5. Run automated tests:

`python test_cases.py`

6. Run performance comparison using the included baseline benchmark results:

`python benchmark.py`

## Project Results

- Total delivery locations: 8
- Total roads: 13
- Shortest path from A to H: 18 km
- Scheduled deliveries: 7
- Greedy delivery route distance: 22 km
- Automated test cases passed: 10 out of 10
- Benchmark graph sizes: 10, 50, 100, 200 and 500 locations

## Real-World Applications

- E-commerce delivery management
- Courier and parcel delivery
- Food delivery scheduling
- Logistics and transportation planning

## Limitations

The system uses a simulated delivery network with fixed positive road distances. Greedy scheduling provides an efficient heuristic solution but does not guarantee a globally optimal delivery tour. The current implementation supports a single delivery vehicle without a mandatory return to the warehouse.

## Conclusion

The project demonstrates the practical application of graphs, priority queues, hashing and greedy algorithms in delivery route optimization. Performance benchmarking and automated testing demonstrate the efficiency and correctness of the implemented system.