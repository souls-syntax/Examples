# Personal Syntax & Reference Snippet Library

Welcome to my personal reference library. This repository serves as a "second brain" for coding syntax, language patterns, and architectural implementations across various domains and languages. 

## Directory Structure

### [BASH](./BASH)
Core shell scripting utilities and command-line tools.
- `bash.md`: General bash syntax.
- `awk.md`: Text processing with AWK.
- `sed.md`: Stream editor references.

### [CUDA](./cuda)
High-performance computing and GPU programming.
- Contains basic CUDA examples (`a_nice_example.cu`).
- Profiling scripts (`nsys.sh`).

### [DSA (Data Structures & Algorithms)](./dsa)
Segmented by language, focusing on fundamental concepts and competitive programming templates.
- **[C++](./dsa/cpp)**: Binary Search, DP, Trees, Graph Algorithms (Dijkstra, Floyd-Warshall, MST), DSU, Backtracking.
- **[Java](./dsa/java)**: Collections framework, OOPs, Streams, Threading, JVM Memory Model, Garbage Collector, and specific structures like TreeSet and HashSet.

### [GO](./GO)
Backend development, robust API design, and Go concurrency patterns.
- **Auth**: JWT generation, validation, and bearer token handling.
- **Database & Metrics**: Raw SQL, `sqlc.yml` config, Goose migrations, Redis connections, and Prometheus metrics.
- **Patterns**: Contains useful paradigms like asynchronous queue workers and concurrent cache race patterns (`aGoodPatternIlikeUsing.go`).

### [Java](./java)
General Java programming concepts.
- Example snippets spanning classes, inheritance, and generic operations.
- `swing.java` for UI basics.
- Concurrency and Timer classes.

### [Python](./python)
Data science, machine learning, and web backend development.
- **[Data Cleaning](./python/data_cleaning)**: Operations using `numpy`, `pandas`, `pyspark`, and general data manipulation (`dataClean.py`).
- **[Web Frameworks](./python)**: Setup and routing examples for **FastAPI** (JWT, DB connections, Celery) and **Flask** (Blueprint factories).
- **[Machine Learning (ML)](./python/ML)**: Extensive reference implementations of core algorithms:
  - Linear/Logistic/Polynomial Regression
  - Decision Trees, Random Forests (Bagging/Boosting)
  - SVM, Naive Bayes, KNN
  - Clustering (K-Means, Hierarchical)
  - Dimensionality Reduction (PCA, SVD)
  - PyTorch fundamentals (`xor_pyTorch.py`)
- **[Database](./python/psycopg2)**: PostgreSQL integration using `psycopg2` for CRUD operations.

