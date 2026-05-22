# Data Structures Implementation

Python implementations of common CSC341 data structures:

- Graphs
- AVL Trees
- B-Trees
- B+ Trees

This repository is structured as a small Python package with examples and tests.

## Project structure

```text
dataStructuresImplementation/
├── src/
│   └── data_structures/
│       ├── graph.py
│       ├── avl_tree.py
│       ├── b_tree.py
│       └── b_plus_tree.py
├── examples/
│   └── demo.py
├── tests/
│   └── test_structures.py
├── pyproject.toml
└── README.md
```

## Run the demo

```bash
python examples/demo.py
```

## Run tests

```bash
python -m unittest discover tests
```

## Data structures included

### Graph

Supports:

- Directed and undirected graphs
- Adding vertices and edges
- Breadth-first search
- Depth-first search

### AVL Tree

Supports:

- Self-balancing insertion
- In-order, pre-order, and post-order traversal
- Height and balance-factor handling

### B-Tree

Supports:

- Insertion
- Search
- Sorted traversal

### B+ Tree

Supports:

- Insertion
- Search
- Leaf-level linked traversal

## Author

Created for CSC341 Data Structures practice.
