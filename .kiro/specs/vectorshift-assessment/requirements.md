# Requirements Document

## Introduction

This specification covers the VectorShift Frontend Technical Assessment, which involves enhancing an existing React/FastAPI application with node-based pipeline functionality. The assessment includes creating reusable components, applying modern styling, implementing dynamic text processing, and integrating frontend-backend communication for pipeline analysis.

## Glossary

- **Node**: A visual component in the pipeline that represents a processing unit with inputs and outputs
- **Handle**: Connection points on nodes that allow linking between different nodes
- **Pipeline**: A collection of connected nodes that form a processing workflow
- **Base_Node**: A reusable component abstraction that provides common functionality for all node types
- **DAG**: Directed Acyclic Graph - a graph with directed edges and no cycles
- **Variable_Detection**: Process of identifying JavaScript variables in double curly bracket format
- **Frontend**: React/JavaScript application located in /frontend directory
- **Backend**: Python/FastAPI application located in /backend directory

## Requirements

### Requirement 1: Node Abstraction and Extension

**User Story:** As a developer, I want to create a reusable base node component, so that I can eliminate code duplication and easily create new node types.

#### Acceptance Criteria

1. THE Base_Node SHALL provide common layout, styling, and handle functionality for all node types
2. WHEN existing nodes are refactored, THE system SHALL maintain identical functionality while using the Base_Node abstraction
3. THE system SHALL support creation of new node types by extending the Base_Node component
4. WHEN five new distinct nodes are created, THE system SHALL demonstrate the flexibility of the Base_Node abstraction
5. THE refactored nodes SHALL eliminate all code duplication present in the original implementation

### Requirement 2: Visual Design Enhancement

**User Story:** As a user, I want a professionally styled interface, so that the application looks modern and is pleasant to use.

#### Acceptance Criteria

1. THE system SHALL apply a unified, visually appealing design to all nodes and components
2. THE design SHALL look professional and similar to modern SaaS platforms
3. THE system SHALL support installation and use of React styling libraries
4. WHEN styling is applied, THE system SHALL maintain all existing functionality
5. THE visual design SHALL be consistent across all node types and UI components

### Requirement 3: Dynamic Text Node Enhancement

**User Story:** As a user, I want the text node to automatically resize and detect variables, so that I can create dynamic content with proper visual feedback.

#### Acceptance Criteria

1. WHEN a user types in the text input field, THE system SHALL automatically resize the field width and height to fit the content
2. THE system SHALL detect JavaScript variables inside double curly brackets using regex patterns
3. WHEN variables are detected in the format {{ variableName }}, THE system SHALL dynamically render new handles on the left side of the node
4. THE variable detection SHALL update in real-time as the user types
5. THE handles SHALL be positioned appropriately to avoid overlap and maintain visual clarity

### Requirement 4: Backend Integration and Pipeline Analysis

**User Story:** As a user, I want to analyze my pipeline structure, so that I can understand the complexity and validity of my workflow.

#### Acceptance Criteria

1. WHEN the submit button is clicked, THE Frontend SHALL send the current pipeline's nodes and edges to the backend endpoint /pipelines/parse
2. THE Backend SHALL calculate the number of nodes and edges in the received pipeline data
3. THE Backend SHALL implement a graph algorithm to determine if the pipeline is a Directed Acyclic Graph
4. THE Backend SHALL return JSON in the format: { "num_nodes": int, "num_edges": int, "is_dag": bool }
5. WHEN the Frontend receives the response, THE system SHALL display a browser alert showing the number of nodes, edges, and DAG status
6. THE pipeline data transmission SHALL include all necessary node and edge information for accurate analysis
7. THE DAG detection algorithm SHALL correctly identify cycles in the graph structure