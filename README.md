# AI Lab External – Set-wise Python Programs

Set-wise Python programs extracted from `AI_Lab_Set_Wise_Python_Programs.ipynb`.

## Programs

- **SET-1 Q1**: [Missionaries and Cannibals using BFS](SET1/Q1.py)
- **SET-1 Q2**: [BFS – path from start node to goal node](SET1/Q2.py)
- **SET-2 Q1**: [Alpha-Beta Pruning](SET2/Q1.py)
- **SET-2 Q2**: [Perceptron – AND logic gate](SET2/Q2.py)
- **SET-3 Q1**: [Perceptron – AND logic gate](SET3/Q1.py)
- **SET-3 Q2**: [8-Queens using Backtracking](SET3/Q2.py)
- **SET-4 Q1**: [Decision Tree Classifier – salary CSV](SET4/Q1.py)
- **SET-4 Q2**: [8-Puzzle – optimal moves using A*](SET4/Q2.py)
- **SET-5 Q1**: [IDDFS – depth and path](SET5/Q1.py)
- **SET-5 Q2**: [Multi-Layer Feed Forward Neural Network (MLFFNN)](SET5/Q2.py)
- **SET-6 Q1**: [Water Jug Problem – 4 litre and 3 litre jugs](SET6/Q1.py)
- **SET-6 Q2**: [K-Nearest Neighbors – Iris dataset](SET6/Q2.py)
- **SET-7 Q1**: [Genetic Algorithm – 8 Queens, 10 random populations](SET7/Q1.py)
- **SET-7 Q2**: [K-Means – Iris dataset](SET7/Q2.py)
- **SET-8 Q1**: [Locally Weighted Regression](SET8/Q1.py)
- **SET-8 Q2**: [Perceptron – OR Logic Gate](SET8/Q2.py)
- **SET-9 Q1**: [Generative AI – Question and Response](SET9/Q1.py)
- **SET-9 Q2**: [Perceptron – OR Logic Gate](SET9/Q2.py)
- **SET-10 Q1**: [Tic-Tac-Toe using Minimax (Human vs AI)](SET10/Q1.py)
- **SET-10 Q2**: [Feed Forward Network – Backpropagation](SET10/Q2.py)
- **SET-11 Q1**: [DFS – Path from Start Node to Goal Node](SET11/Q1.py)
- **SET-11 Q2**: [CNN – Cat or Dog Image Classification](SET11/Q2.py)
- **SET-12 Q1**: [Find-S – EnjoySport dataset](SET12/Q1.py)
- **SET-12 Q2**: [BFS – 8-Puzzle path and moves](SET12/Q2.py)

## Setup & Requirements

```bash
pip install scikit-learn pandas numpy matplotlib
```

Additional requirements for specific programs:
- **SET4/Q1.py**: Requires `salary.csv` (`Experience`, `SalaryClass`).
- **SET9/Q1.py**: Requires `openai` (`pip install openai`) and `OPENAI_API_KEY` environment variable.
- **SET11/Q2.py**: Requires `tensorflow` (`pip install tensorflow matplotlib`) and `dataset/train/{cats,dogs}/`, `dataset/validation/{cats,dogs}/`.
- **SET12/Q1.py**: Requires `enjoysport.csv` (`Sky`, `AirTemp`, `Humidity`, `Wind`, `Water`, `Forecast`, `EnjoySport`).
