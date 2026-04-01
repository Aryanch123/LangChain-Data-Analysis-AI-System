# Command Reference

## Quick Commands

### Start Interactive Mode
```bash
python main.py --interactive
```

### Run with Data File
```bash
python main.py --data ./data/sample.csv --query "Your question here"
```

### Agent Only (No RAG)
```bash
python main.py --data ./data/sample.csv --query "Your question" --no-rag
```

### Run Tests
```bash
python test_system.py
```

### Download Data
```bash
python download_data.py
```

---

## Interactive Commands

Inside interactive mode (after starting with `--interactive`):

```
load ./data/sample.csv
  → Load a CSV file

analyze what is the average salary?
  → Ask a question about the data

analyze show me top 5 salaries
  → Get specific analysis

exit
  → Quit the system
```

---

## Example Queries

### Exploration
- "What does this dataset look like?"
- "How many rows and columns?"
- "What are the data types?"
- "Show me the first few records"
- "How many missing values?"

### Analysis
- "What is the average salary?"
- "Calculate mean age by department"
- "Find outliers in the salary column"
- "Show correlation between age and salary"
- "Analyze survival rates by passenger class"

### Filtering
- "Show me employees with salary > 50000"
- "Filter for engineering department"
- "Get records where age < 30"

### Aggregation
- "Group by department and calculate average salary"
- "Count employees by department"
- "Sum sales by region"

### Advanced
- "Perform a regression analysis on salary vs experience"
- "Run a t-test comparing salaries between departments"
- "Analyze categorical distribution of departments"
- "Create a cross-tabulation of department vs category"

---

## Common Issues & Solutions

### "OPENAI_API_KEY not set"
```bash
# Edit .env file and add:
OPENAI_API_KEY=sk-your-actual-key-here
```

### "No dataset loaded"
```bash
# In interactive mode, first load data:
load ./data/sample.csv
# Then ask your question
```

### "File not found"
```bash
# Use correct path:
load ./data/sample.csv  # Correct
load data/sample.csv     # Also works
load sample.csv          # May not work - use full path
```

### "No vector store found"
```bash
# Use --no-rag flag to skip RAG:
python main.py --data ./data/sample.csv --query "Your question" --no-rag
```

---

## Python API Usage

### Direct Agent Usage
```python
from workflows.agent_workflow import DataAnalysisAgent

agent = DataAnalysisAgent()
agent._tool_load_data("./data/sample.csv")
result = agent.analyze("Calculate average salary by department")
print(result)
```

### Hybrid Workflow (with RAG)
```python
from workflows.hybrid_workflow import HybridAnalysisWorkflow

workflow = HybridAnalysisWorkflow(enable_rag=True)
workflow.load_data("./data/sample.csv")
result = workflow.analyze("What patterns exist in the data?")
print(result["agent_analysis"])
print(result["combined_insights"])
```

### Direct Tool Usage
```python
from agents.data_tools import load_csv, explore_dataset, calculate_statistics

df = load_csv("./data/sample.csv")
info = explore_dataset(df)
stats = calculate_statistics(df, ["Age", "Salary"])
```

---

## Configuration

Edit `config.py` to customize:

```python
# LLM Settings
OPENAI_API_KEY = "your-key"
LLM_MODEL = "gpt-3.5-turbo"  # or "gpt-4"
TEMPERATURE = 0.7  # 0=deterministic, 1=creative

# Agent Settings
AGENT_MAX_ITERATIONS = 10  # Max reasoning steps

# RAG Settings
VECTOR_DB_PATH = "./retrievers/chroma_db"
CHUNK_SIZE = 500  # Smaller = more specific
RETRIEVAL_K = 5   # Number of results

# Data Paths
DATA_DIR = "./data"
PROCESSED_DIR = "./processed"
```

---

## File Descriptions

| File | What it does |
|------|-------------|
| `main.py` | Entry point - CLI interface |
| `config.py` | System configuration |
| `agents/data_tools.py` | Data loading & exploration |
| `agents/analysis_tools.py` | Statistics & ML analysis |
| `workflows/agent_workflow.py` | LangChain agent |
| `workflows/hybrid_workflow.py` | Agent + RAG combined |
| `retrievers/rag_setup.py` | Vector database setup |
| `test_system.py` | System tests |
| `download_data.py` | Download/create datasets |

---

## Dataset Locations

- **Sample Data:** `./data/sample.csv` (included)
- **User Data:** Place CSVs in `./data/` directory
- **Processed:** `./processed/` (for cleaned data)

---

## Help & Documentation

- **Quick Start:** Read `QUICKSTART.md`
- **Full Docs:** Read `README.md`
- **Implementation:** Read `IMPLEMENTATION_SUMMARY.md`
- **Status:** Read `COMPLETED.md`

---

## Support

1. Check documentation files (README.md, QUICKSTART.md)
2. Run `python test_system.py` to diagnose issues
3. Review error messages carefully
4. Ensure OPENAI_API_KEY is set in `.env`
5. Verify data file exists and is accessible

---

## Tips & Tricks

- Use `--no-rag` flag for faster queries (agent only)
- Ask clarifying questions if agent seems confused
- Provide column names when asking about specific data
- Agent works best with structured (CSV) data
- Results are deterministic with `TEMPERATURE = 0`
- RAG helps with context when you have documentation

---

**Created:** January 12, 2026
**System Status:** Production Ready ✅
