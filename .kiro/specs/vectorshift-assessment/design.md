# Design Document

## Overview

This design document outlines the technical approach for enhancing the VectorShift Frontend Technical Assessment application. The solution focuses on creating a scalable node-based architecture with modern styling, dynamic text processing capabilities, and robust backend integration for pipeline analysis.

## Architecture

The application follows a React frontend with FastAPI backend architecture:

```
Frontend (React/JavaScript)
├── Base Node Abstraction Layer
├── Specialized Node Components
├── Styling System (Tailwind CSS)
├── Pipeline Management
└── Backend Communication

Backend (Python/FastAPI)
├── Pipeline Analysis Engine
├── Graph Algorithm Implementation
└── REST API Endpoints
```

## Components and Interfaces

### Base Node Component

The `BaseNode` component serves as the foundation for all node types:

```javascript
interface BaseNodeProps {
  id: string;
  data: Record<string, any>;
  title: string;
  children: React.ReactNode;
  handles: HandleConfig[];
  width?: number;
  height?: number;
  className?: string;
}

interface HandleConfig {
  type: "source" | "target";
  position: Position;
  id: string;
  style?: React.CSSProperties;
}
```

### Enhanced Text Node

The text node extends the base node with dynamic capabilities:

```javascript
interface TextNodeData {
  text: string;
  variables: string[];
  autoResize: boolean;
}

interface VariableHandle {
  variableName: string;
  handleId: string;
  position: number;
}
```

### Pipeline Analysis Interface

Backend pipeline analysis structure:

```python
class PipelineData(BaseModel):
    nodes: List[NodeData]
    edges: List[EdgeData]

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

class AnalysisResult(BaseModel):
    num_nodes: int
    num_edges: int
    is_dag: bool
```

## Data Models

### Node State Management

Each node maintains its state through React hooks:

```javascript
const useNodeState = (initialData) => {
  const [nodeData, setNodeData] = useState(initialData);
  const [isValid, setIsValid] = useState(true);
  const [errors, setErrors] = useState([]);

  return { nodeData, setNodeData, isValid, errors };
};
```

### Variable Detection Model

Text node variable detection uses regex patterns:

```javascript
const VARIABLE_PATTERN = /\{\{\s*([a-zA-Z_$][a-zA-Z0-9_$]*)\s*\}\}/g;

interface DetectedVariable {
  name: string;
  startIndex: number;
  endIndex: number;
  fullMatch: string;
}
```

## Correctness Properties

_A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees._

### Property 1: Base Node Inheritance

_For any_ node type that extends the Base_Node component, all common functionality (layout, styling, handles) should be inherited and work correctly
**Validates: Requirements 1.1**

### Property 2: Refactoring Preservation

_For any_ existing node functionality, refactoring to use Base_Node abstraction should produce identical behavior to the original implementation
**Validates: Requirements 1.2**

### Property 3: Node Extension Capability

_For any_ new node type created by extending Base_Node, the node should function correctly within the pipeline system
**Validates: Requirements 1.3**

### Property 4: Styling Library Integration

_For any_ React styling library installation, the system should import and use the library without compilation or runtime errors
**Validates: Requirements 2.3**

### Property 5: Functionality Preservation After Styling

_For any_ existing functionality, applying styling should not break or alter the core behavior of the system
**Validates: Requirements 2.4**

### Property 6: Design Consistency

_For any_ node type or UI component, the visual design should use consistent styling patterns and design tokens
**Validates: Requirements 2.5**

### Property 7: Auto-Resize Behavior

_For any_ text input content, the text field should automatically adjust its width and height to accommodate the content size
**Validates: Requirements 3.1**

### Property 8: Variable Detection Accuracy

_For any_ text containing JavaScript variables in double curly brackets, the regex pattern should correctly identify all variables
**Validates: Requirements 3.2**

### Property 9: Dynamic Handle Generation

_For any_ detected variables in text, the system should dynamically create corresponding handles on the left side of the node
**Validates: Requirements 3.3**

### Property 10: Real-time Variable Updates

_For any_ text input changes, variable detection and handle generation should update immediately without delay
**Validates: Requirements 3.4**

### Property 11: Handle Positioning

_For any_ set of dynamically generated handles, they should be positioned without overlap and maintain visual clarity
**Validates: Requirements 3.5**

### Property 12: Pipeline Data Transmission

_For any_ submit button click, the frontend should send complete pipeline data (nodes and edges) to the backend endpoint
**Validates: Requirements 4.1**

### Property 13: Node and Edge Counting

_For any_ pipeline data received by the backend, the calculated number of nodes and edges should match the actual count in the data
**Validates: Requirements 4.2**

### Property 14: DAG Detection Algorithm

_For any_ graph structure, the algorithm should correctly determine whether it forms a Directed Acyclic Graph
**Validates: Requirements 4.3**

### Property 15: Response Format Compliance

_For any_ backend analysis response, the JSON should match the exact format: { "num_nodes": int, "num_edges": int, "is_dag": bool }
**Validates: Requirements 4.4**

### Property 16: Alert Display

_For any_ successful backend response, the frontend should display a browser alert containing the nodes, edges, and DAG status information
**Validates: Requirements 4.5**

### Property 17: Complete Data Transmission

_For any_ pipeline analysis request, all necessary node and edge information should be included for accurate backend processing
**Validates: Requirements 4.6**

### Property 18: Cycle Detection

_For any_ graph with cycles, the DAG detection algorithm should correctly identify the presence of cycles and return false for is_dag
**Validates: Requirements 4.7**

<function_calls>
<invoke name="prework">
<parameter name="featureName">vectorshift-assessment

## Error Handling

### Frontend Error Handling

1. **Node Validation**: Each node validates its input data and displays appropriate error states
2. **API Communication**: Network errors during backend communication are caught and displayed to users
3. **Variable Detection**: Invalid variable syntax is handled gracefully without breaking the UI
4. **Auto-resize**: Text field resizing handles edge cases like extremely long content

### Backend Error Handling

1. **Input Validation**: Pipeline data is validated for required fields and proper structure
2. **Graph Analysis**: Malformed graph data is handled with appropriate error responses
3. **API Responses**: All endpoints return consistent error formats with meaningful messages

## Testing Strategy

### Dual Testing Approach

The testing strategy employs both unit testing and property-based testing to ensure comprehensive coverage:

**Unit Tests**: Focus on specific examples, edge cases, and error conditions

- Individual node component behavior
- API endpoint responses with known data
- Edge cases like empty pipelines or malformed data
- Integration between frontend and backend components

**Property-Based Tests**: Verify universal properties across all inputs

- Base node inheritance across different node types
- Variable detection with randomly generated text inputs
- DAG detection with various graph configurations
- Auto-resize behavior with different content sizes

**Testing Configuration**:

- Property-based tests will use Jest with fast-check library for JavaScript
- Each property test runs minimum 100 iterations for thorough coverage
- Backend tests use pytest with Hypothesis for property-based testing
- Each test references its corresponding design document property

**Test Tags Format**:

```javascript
// Feature: vectorshift-assessment, Property 1: Base Node Inheritance
test('base node inheritance property', () => { ... });
```

### Technology Stack

**Frontend Testing**:

- Jest for unit testing framework
- React Testing Library for component testing
- fast-check for property-based testing
- Mock Service Worker for API mocking

**Backend Testing**:

- pytest for unit testing framework
- Hypothesis for property-based testing
- FastAPI TestClient for API testing

The testing approach ensures that both concrete examples work correctly (unit tests) and that the system behaves properly across all possible inputs (property tests), providing comprehensive validation of the system's correctness properties.
