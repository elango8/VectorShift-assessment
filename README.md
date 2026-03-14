# 🔧 Pipeline Builder

A full-stack application that allows users to **visually build data pipelines** using a drag-and-drop node-based interface. Connect different node types on an interactive canvas, submit the pipeline, and get instant analysis — including DAG validation, cycle detection, and execution order.

![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

---

## 📖 Description

Pipeline Builder provides an intuitive visual interface for constructing data processing pipelines. Users can drag various node types onto a canvas, connect them with edges to define data flow, and submit the pipeline for backend analysis. The FastAPI backend parses the graph structure to determine whether it forms a **Directed Acyclic Graph (DAG)**, detects cycles, counts nodes and edges, and returns the topological execution order for valid pipelines.

---

## ✨ Features

- **Drag & Drop Interface** — Easily add nodes to the canvas from the toolbar
- **Multiple Node Types** — Input, Output, LLM, Text, Number, Boolean, API, Math, and Delay nodes
- **Visual Edge Connections** — Connect nodes to define data flow between them
- **Pipeline Submission** — Submit the pipeline to the backend for analysis with one click
- **Node & Edge Count** — Displays total number of nodes and edges in the pipeline
- **DAG Detection** — Determines if the pipeline forms a valid Directed Acyclic Graph
- **Cycle Detection** — Identifies and reports cycles within the pipeline
- **Execution Order** — Shows the topological execution order for valid DAG pipelines

---

## 🛠️ Tech Stack

### Frontend
| Technology | Purpose |
|------------|---------|
| [React](https://reactjs.org/) | UI framework |
| [React Flow](https://reactflow.dev/) | Node-based graph editor |
| [Zustand](https://zustand-demo.pmnd.rs/) | Lightweight state management |

### Backend
| Technology | Purpose |
|------------|---------|
| [FastAPI](https://fastapi.tiangolo.com/) | Python web framework for APIs |
| [Python](https://www.python.org/) | Backend runtime |

---

## 📁 Project Structure

```
pipeline-builder/
├── frontend/                  # React frontend application
│   ├── public/                # Static assets
│   ├── src/
│   │   ├── nodes/             # Node type components
│   │   │   ├── BaseNode.js    # Reusable base node layout
│   │   │   ├── inputNode.js   # Input node
│   │   │   ├── outputNode.js  # Output node
│   │   │   ├── llmNode.js     # LLM node
│   │   │   ├── textNode.js    # Text node
│   │   │   ├── numberNode.js  # Number node
│   │   │   ├── booleanNode.js # Boolean node
│   │   │   ├── apiNode.js     # API node
│   │   │   ├── mathNode.js    # Math node
│   │   │   └── delayNode.js   # Delay node
│   │   ├── App.js             # Main application component
│   │   ├── ui.js              # Pipeline canvas (React Flow)
│   │   ├── toolbar.js         # Draggable node toolbar
│   │   ├── draggableNode.js   # Draggable node component
│   │   ├── store.js           # Zustand state management
│   │   ├── submit.js          # Pipeline submission & analysis
│   │   ├── index.js           # Application entry point
│   │   └── index.css          # Global styles
│   ├── package.json
│   └── .gitignore
│
├── backend/                   # FastAPI backend application
│   └── main.py                # API endpoints & DAG analysis logic
│
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- **Node.js** (v16 or higher) & **npm**
- **Python** (v3.8 or higher) & **pip**

### Installation

#### 1. Clone the repository

```bash
git clone https://github.com/your-username/pipeline-builder.git
cd pipeline-builder
```

#### 2. Set up the Frontend

```bash
cd frontend
npm install
```

#### 3. Set up the Backend

```bash
cd backend
pip install -r requirements.txt
```

---

## ▶️ Running the Application

### Start the Backend Server

```bash
cd backend
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

### Start the Frontend Development Server

```bash
cd frontend
npm start
```

The app will open in your browser at `http://localhost:3000`

---

## 🔌 API Endpoints

| Method | Endpoint          | Description                        |
|--------|-------------------|------------------------------------|
| `POST` | `/pipelines/parse`| Analyze the submitted pipeline     |

### Sample Request Body

```json
{
  "nodes": ["node1", "node2", "node3"],
  "edges": [
    { "source": "node1", "target": "node2" },
    { "source": "node2", "target": "node3" }
  ]
}
```

### Sample Response

```json
{
  "num_nodes": 3,
  "num_edges": 2,
  "is_dag": true
}
```

---

## 🖼️ How It Works

1. **Drag** node types from the toolbar onto the canvas
2. **Connect** nodes by drawing edges between their ports
3. **Configure** node parameters as needed
4. **Submit** the pipeline using the submit button
5. **View** the analysis results — node count, edge count, DAG status, and execution order

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
