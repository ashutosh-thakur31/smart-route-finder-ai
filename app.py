import streamlit as st
from data.graph import graph
from data.coords import coords
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.astar import astar
import folium
from streamlit_folium import st_folium
import networkx as nx
import matplotlib.pyplot as plt

# ------------------------
# PAGE SETTINGS
# ------------------------
st.set_page_config(layout="wide", initial_sidebar_state="expanded")

# ------------------------
# FIX MISSING NODES
# ------------------------
for city in list(graph.keys()):
    for neighbor in graph[city]:
        if neighbor not in graph:
            graph[neighbor] = {}

# ------------------------
# SESSION STATE INIT
# ------------------------
if "path" not in st.session_state:
    st.session_state.path = None
    st.session_state.dist = None

# ------------------------
# UI
# ------------------------
st.title("Smart Route System")
st.write("Find routes between Punjab cities using AI search algorithms.")

cities = list(graph.keys())

# Sidebar
start = st.sidebar.selectbox("Start City", cities)
end = st.sidebar.selectbox("Destination City", cities)
algo = st.sidebar.selectbox("Algorithm", ["BFS", "DFS", "A*"])

# ------------------------
# BUTTON CLICK
# ------------------------
if st.sidebar.button("Find Route"):

    if algo == "BFS":
        path, dist = bfs(graph, start, end)
    elif algo == "DFS":
        path, dist = dfs(graph, start, end)
    else:
        path, dist = astar(graph, start, end)

    # Save result
    st.session_state.path = path
    st.session_state.dist = dist

# ------------------------
# DISPLAY RESULT (FIXED)
# ------------------------
if st.session_state.path:

    path = st.session_state.path
    dist = st.session_state.dist

    st.subheader("Result")

    st.write("Route:", " → ".join(path))
    st.write("Total Distance:", dist, "km")

    # =======================
    # GRAPH VISUALIZATION
    # =======================
    st.subheader("Graph View")

    G = nx.Graph()

    for node in graph:
        for neighbor in graph[node]:
            weight = graph[node][neighbor]["distance"]
            G.add_edge(node, neighbor, weight=weight)

    pos = nx.spring_layout(G)

    fig, ax = plt.subplots(figsize=(10, 7))

    # Draw full graph
    nx.draw(G, pos, with_labels=True, node_color='lightgray', edge_color='gray', ax=ax)

    # Highlight path
    path_edges = list(zip(path, path[1:]))

    nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='red', ax=ax)
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=2, ax=ax)

    st.pyplot(fig)

    # =======================
    # MAP VISUALIZATION
    # =======================
    st.subheader("Map View")

    m = folium.Map(location=[30.9, 75.8], zoom_start=7)

    route_coords = []

    for city in path:
        lat, lon = coords.get(city, (30.9, 75.8))
        route_coords.append((lat, lon))
        folium.Marker([lat, lon], popup=city).add_to(m)

    folium.PolyLine(route_coords, color="blue", weight=5).add_to(m)

    st_folium(m, width=700, height=500)

# ------------------------
# FOOTER
# ------------------------
st.markdown("""
<style>
.footer {
    position: fixed;
    bottom: 10px;
    width: 100%;
    text-align: center;
    color: gray;
}
</style>

<div class="footer">
Created by Ashutosh Thakur
</div>
""", unsafe_allow_html=True)