from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
from collections import defaultdict, deque

app = FastAPI()

# Add CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response validation
class NodeData(BaseModel):
    id: str
    type: str
    position: Dict[str, float]
    data: Dict[str, Any]

class EdgeData(BaseModel):
    id: str
    source: str
    target: str
    sourceHandle: str
    targetHandle: str

class PipelineData(BaseModel):
    nodes: List[NodeData]
    edges: List[EdgeData]

class AnalysisResult(BaseModel):
    num_nodes: int
    num_edges: int
    is_dag: bool

def is_directed_acyclic_graph(nodes: List[NodeData], edges: List[EdgeData]) -> bool:
    """
    Check if the pipeline forms a Directed Acyclic Graph (DAG) using Kahn's algorithm.
    
    Args:
        nodes: List of node data
        edges: List of edge data
        
    Returns:
        bool: True if the graph is a DAG, False if it contains cycles
    """
    if not nodes:
        return True
    
    # Build adjacency list and in-degree count
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    
    # Initialize all nodes with in-degree 0
    for node in nodes:
        in_degree[node.id] = 0
    
    # Build the graph and calculate in-degrees
    for edge in edges:
        graph[edge.source].append(edge.target)
        in_degree[edge.target] += 1
    
    # Kahn's algorithm for topological sorting
    queue = deque()
    
    # Add all nodes with in-degree 0 to the queue
    for node_id in in_degree:
        if in_degree[node_id] == 0:
            queue.append(node_id)
    
    processed_count = 0
    
    while queue:
        current = queue.popleft()
        processed_count += 1
        
        # Process all neighbors
        for neighbor in graph[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    # If we processed all nodes, it's a DAG
    return processed_count == len(nodes)

@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

@app.post('/pipelines/parse', response_model=AnalysisResult)
def parse_pipeline(pipeline_data: PipelineData):
    """
    Analyze a pipeline to determine if it's a valid DAG and return statistics.
    
    Args:
        pipeline_data: The pipeline data containing nodes and edges
        
    Returns:
        AnalysisResult: Contains node count, edge count, and DAG status
    """
    try:
        # Calculate basic statistics
        num_nodes = len(pipeline_data.nodes)
        num_edges = len(pipeline_data.edges)
        
        # Check if it's a DAG
        is_dag = is_directed_acyclic_graph(pipeline_data.nodes, pipeline_data.edges)
        
        return AnalysisResult(
            num_nodes=num_nodes,
            num_edges=num_edges,
            is_dag=is_dag
        )
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error analyzing pipeline: {str(e)}")
