# backend/main.py
# Pipeline analysis API — accepts pipeline data and checks if it's a DAG.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Any
from collections import defaultdict

app = FastAPI()

# Allow frontend (port 3000) to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Node(BaseModel):
    id: str
    type: Optional[str] = None
    position: Optional[Any] = None
    data: Optional[Any] = None
    # Accept any additional fields from React Flow
    class Config:
        extra = "allow"


class Edge(BaseModel):
    id: Optional[str] = None
    source: str
    target: str
    sourceHandle: Optional[str] = None
    targetHandle: Optional[str] = None
    # Accept any additional fields from React Flow
    class Config:
        extra = "allow"


class Pipeline(BaseModel):
    nodes: List[Node]
    edges: List[Edge]


def is_dag(nodes: List[Node], edges: List[Edge]) -> bool:
    """
    Check whether the directed graph is a DAG (Directed Acyclic Graph)
    using DFS-based cycle detection.

    Returns True if the graph has NO cycles (is a valid DAG).
    """
    # Build adjacency list
    adj = defaultdict(list)
    node_ids = {node.id for node in nodes}
    for edge in edges:
        adj[edge.source].append(edge.target)

    # DFS states: 0 = unvisited, 1 = in current path, 2 = fully processed
    state = {nid: 0 for nid in node_ids}

    def has_cycle(node_id: str) -> bool:
        if state[node_id] == 1:
            return True  # Back edge — cycle detected
        if state[node_id] == 2:
            return False  # Already processed — no cycle from here

        state[node_id] = 1  # Mark as in current path
        for neighbor in adj.get(node_id, []):
            if neighbor in state and has_cycle(neighbor):
                return True

        state[node_id] = 2  # Mark as fully processed
        return False

    # Run DFS from every unvisited node
    for nid in node_ids:
        if state[nid] == 0:
            if has_cycle(nid):
                return False  # Has cycle → NOT a DAG

    return True  # No cycles found → IS a DAG


@app.get('/')
def read_root():
    return {'Ping': 'Pong'}


@app.post('/pipelines/parse')
def parse_pipeline(pipeline: Pipeline):
    """
    Analyze the submitted pipeline:
    1. Count number of nodes
    2. Count number of edges
    3. Check whether the graph is a DAG
    """
    num_nodes = len(pipeline.nodes)
    num_edges = len(pipeline.edges)
    dag = is_dag(pipeline.nodes, pipeline.edges)

    return {
        'num_nodes': num_nodes,
        'num_edges': num_edges,
        'is_dag': dag,
    }
