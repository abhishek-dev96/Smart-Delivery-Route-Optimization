import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

from graph import DeliveryGraph
from algorithms import dijkstra, optimized_greedy


st.set_page_config(
    page_title="Smart Delivery Route Optimization",
    page_icon="🚚",
    layout="wide"
)


network = DeliveryGraph()

filename = Path(__file__).with_name("delivery_data.csv")

network.load_data(filename)

locations = sorted(network.graph.keys())


def visualize_graph(route=None):

    G = nx.Graph()

    for source, roads in network.graph.items():

        G.add_node(source)

        for destination, distance in roads:

            G.add_edge(
                source,
                destination,
                weight=distance
            )

    pos = nx.spring_layout(G, seed=42)

    fig, ax = plt.subplots(figsize=(10, 6))

    nx.draw_networkx(
        G,
        pos,
        ax=ax,
        node_color="#2563eb",
        node_size=1400,
        font_color="white",
        font_weight="bold",
        edge_color="#94a3b8",
        width=2
    )

    labels = nx.get_edge_attributes(G, "weight")

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=labels,
        ax=ax
    )

    if route and len(route) > 1:

        route_edges = list(
            zip(route[:-1], route[1:])
        )

        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=route_edges,
            edge_color="#16a34a",
            width=5,
            ax=ax
        )

    ax.set_title("Delivery Route Network")
    ax.axis("off")

    st.pyplot(fig)
    plt.close(fig)


st.title("🚚 Smart Delivery Route Optimization System")

st.markdown(
    "### DSA Capstone Project | Intelligent Logistics"
)

st.caption(
    "Dijkstra Algorithm | Greedy Scheduling | Graph Data Structure"
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Locations",
    network.total_locations()
)

col2.metric(
    "Total Roads",
    network.total_roads()
)

col3.metric(
    "Algorithms",
    2
)


st.sidebar.title("Navigation")

option = st.sidebar.radio(
    "Select Module",
    [
        "Delivery Network",
        "Shortest Path",
        "Delivery Scheduling"
    ]
)


if option == "Delivery Network":

    st.header("Delivery Network Overview")

    visualize_graph()

    st.subheader("Delivery Dataset")

    data = pd.read_csv(filename)

    st.dataframe(
        data,
        use_container_width=True
    )


elif option == "Shortest Path":

    st.header("Shortest Path Optimization")

    col1, col2 = st.columns(2)

    source = col1.selectbox(
        "Source Location",
        locations
    )

    destination = col2.selectbox(
        "Destination Location",
        locations,
        index=len(locations) - 1
    )

    if st.button("Calculate Shortest Path"):

        try:

            route, distance = dijkstra(
                network.graph,
                source,
                destination
            )

            if route:

                st.success(
                    "Shortest path calculated successfully!"
                )

                st.metric(
                    "Shortest Distance",
                    f"{distance:.2f} km"
                )

                st.write(
                    "Route:",
                    " → ".join(route)
                )

                visualize_graph(route)

            else:

                st.error("Destination is unreachable")

        except ValueError as error:

            st.error(str(error))


elif option == "Delivery Scheduling":

    st.header("Greedy Delivery Scheduling")

    start = st.selectbox(
        "Warehouse Location",
        locations
    )

    available = [
        location for location in locations
        if location != start
    ]

    deliveries = st.multiselect(
        "Select Delivery Locations",
        available,
        default=available
    )

    if st.button("Optimize Delivery Schedule"):

        try:

            schedule, route, distance = optimized_greedy(
                network.graph,
                start,
                deliveries
            )

            st.success(
                "Delivery schedule calculated successfully!"
            )

            col1, col2 = st.columns(2)

            col1.metric(
                "Total Distance",
                f"{distance:.2f} km"
            )

            col2.metric(
                "Scheduled Deliveries",
                len(schedule) - 1
            )

            st.write(
                "Delivery Order:",
                " → ".join(schedule)
            )

            st.write(
                "Complete Route:",
                " → ".join(route)
            )

            visualize_graph(route)

            schedule_data = pd.DataFrame({
                "Stop Number": range(1, len(schedule)),
                "Delivery Location": schedule[1:]
            })

            st.subheader("Delivery Schedule")

            st.dataframe(
                schedule_data,
                use_container_width=True
            )

        except ValueError as error:

            st.error(str(error))


st.divider()

st.caption(
    "Smart Delivery Route Optimization | DSA Capstone Project"
)