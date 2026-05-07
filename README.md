# MALICIOUS LOGIN DETECTOR

Semester Project - Algorithms & Data Structures

## Project Structure

```
login_detector/
├── include/                    # Header files
│   ├── common_types.h          # Shared data structures
│   ├── module1_storage.h       # Arrays & Linked Lists
│   ├── module2_stack.h         # Stack operations
│   ├── module3_queue.h         # Queue operations
│   ├── module4_search.h        # Search algorithms
│   ├── module5_sorting.h       # Sorting algorithms
│   ├── module6_tree.h          # Tree operations
│   ├── module7_graph.h         # Graph operations
│   ├── data_loader.h           # I/O operations
│   └── utils.h                 # Utility functions
├── src/                        # Implementation files
│   ├── main.c                  # Main program
│   ├── module1_storage.c       # Module 1 implementation
│   ├── module2_stack.c         # Module 2 implementation
│   ├── module3_queue.c         # Module 3 implementation
│   ├── module4_search.c        # Module 4 implementation
│   ├── module5_sorting.c       # Module 5 implementation
│   ├── module6_tree.c          # Module 6 implementation
│   ├── module7_graph.c         # Module 7 implementation
│   ├── data_loader.c           # I/O implementation
│   └── utils.c                 # Utility implementation
├── obj/                        # Compiled object files (generated)
├── bin/                        # Executable (generated)
├── data/                       # Input data
│   └── data.csv                # Sample login data
├── Makefile                    # Build configuration
└── README.md                   # This file
```

## Building the Project

```bash
# Build the project
make

# Run the program
make run

# Clean build files
make clean
```

## Modules Overview

1. **Module 1 - Storage**: Arrays & Linked Lists for storing login attempts
2. **Module 2 - Stack**: Track consecutive login failures
3. **Module 3 - Queue**: Process login requests (FIFO & Priority)
4. **Module 4 - Search**: Linear & Binary search for IP blacklist
5. **Module 5 - Sorting**: Compare sorting algorithms (Bubble, Insertion, Quick, Merge)
6. **Module 6 - Tree**: Classification tree for attack detection
7. **Module 7 - Graph**: Network analysis of attack patterns (DFS/BFS)

## Data Format

The `data.csv` file should be in the format:
```
timestamp,username,status,ip_address
```

Example:
```
1,alice,SUCCESS,192.168.1.1
2,bob,FAILED,192.168.1.2
```
