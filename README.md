# LangChain Data Analysis AI System

An intelligent data analysis system combining autonomous agents and RAG (Retrieval-Augmented Generation) capabilities using LangChain.

## Features

### Agent-Based Analysis
- **Data Loading & Exploration**: Inspect dataset structure, types, missing values
- **Data Filtering & Aggregation**: Dynamic data manipulation with multiple conditions
- **Statistical Analysis**: Descriptive statistics, correlations, outlier detection
- **Categorical Analysis**: Distribution analysis and cross-tabulation
- **Autonomous Reasoning**: Multi-step analytical workflows

### RAG (Retrieval-Augmented Generation)
- **Document Indexing**: Store and retrieve analysis examples and documentation
- **Semantic Search**: Find relevant reference materials for current analysis
- **Context-Aware Insights**: Combine agent analysis with retrieved knowledge

### Hybrid Workflow
- Automatic data exploration via agent
- Reference material retrieval via RAG
- Enhanced insights combining both approaches

## Project Structure

```
RAG Titanic/
├── data/                 # Raw datasets
├── processed/            # Processed/cleaned data
├── agents/              # Agent tools and logic
│   ├── data_tools.py    # Data loading, filtering, exploration
│   └── analysis_tools.py # Statistical and ML analysis
├── retrievers/          # RAG components
│   └── rag_setup.py     # Vector store and retrieval setup
├── workflows/           # Core workflows
│   ├── agent_workflow.py # Agent implementation
│   └── hybrid_workflow.py # Hybrid agent + RAG
├── prompts/             # System prompts
├── config.py            # Configuration
├── main.py              # Entry point
└── requirements.txt     # Dependencies
```

## Installation

1. **Clone/Setup project**
   ```bash
   cd "RAG Titanic"
   ```

2. **Create Python environment** (optional but recommended)
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   LLM_MODEL=gpt-3.5-turbo
   ```

## Quick Start

### Load and Analyze Data

```bash
python main.py --data data/titanic.csv --query "What factors affect survival rates?"
```

### Interactive Mode

```bash
python main.py --interactive
```

Then use commands:
- `load <filepath>` - Load a CSV dataset
- `analyze <query>` - Run analysis on current dataset
- `exit` - Quit

### Disable RAG (Agent Only)

```bash
python main.py --data data/titanic.csv --query "Summary statistics for numeric columns" --no-rag
```

## Usage Examples

### Load Titanic Dataset
```python
from workflows.hybrid_workflow import HybridAnalysisWorkflow

workflow = HybridAnalysisWorkflow(enable_rag=True)
workflow.load_data("data/titanic.csv")
```

### Run Analysis
```python
result = workflow.analyze("Analyze survival rates by passenger class")
print(result["agent_analysis"])
print(result["combined_insights"])
```

### Access Agent Directly
```python
from workflows.agent_workflow import DataAnalysisAgent

agent = DataAnalysisAgent()
agent._tool_load_data("data/titanic.csv")
response = agent.analyze("Calculate mean age by gender")
print(response)
```

## Agent Capabilities

### Data Tools
- `load_data(filepath)` - Load CSV files
- `explore_dataset()` - Get dataset overview
- `get_column_info(column)` - Detailed column analysis
- `filter_data(conditions)` - Dynamic filtering
- `aggregate_data(group_by, aggregations)` - Grouping and aggregation
- `calculate_statistics(columns)` - Statistical summaries
- `compute_correlation()` - Correlation matrix
- `sort_and_limit(column, limit)` - Sorting

### Analysis Tools
- `detect_outliers(column, method)` - Outlier detection (IQR/Z-score)
- `categorical_analysis(column)` - Category distribution
- `cross_tabulation(col1, col2)` - Crosstab analysis
- `perform_regression(target, features)` - Linear regression
- `perform_hypothesis_test(test_type, ...)` - Statistical tests

## Configuration

Edit `config.py` to customize:

```python
# LLM Settings
OPENAI_API_KEY = "your_key"
LLM_MODEL = "gpt-3.5-turbo"
TEMPERATURE = 0.7

# Agent Settings
AGENT_MAX_ITERATIONS = 10

# RAG Settings
VECTOR_DB_PATH = "./retrievers/chroma_db"
CHUNK_SIZE = 500
RETRIEVAL_K = 5

# Data Paths
DATA_DIR = "./data"
PROCESSED_DIR = "./processed"
```

## Adding Analysis Examples (RAG)

Create `.txt` files in a directory and load them into RAG:

```python
from retrievers.rag_setup import load_documents_from_directory, create_retriever

documents = load_documents_from_directory("./examples")
retriever = create_retriever(documents)
```

## Troubleshooting

**Issue**: "No OpenAI API key found"
- Solution: Set `OPENAI_API_KEY` in `.env` file or environment

**Issue**: "No dataset loaded"
- Solution: Use `load_data()` first before analyzing

**Issue**: "Vector store not found"
- Solution: Create RAG store or use `--no-rag` flag to run agent-only

## Next Steps

1. **Download Titanic dataset** from Kaggle and place in `data/`
2. **Create analysis examples** and add to RAG store
3. **Customize system prompts** in `prompts/system_prompts.py`
4. **Extend tools** in `agents/` for domain-specific analysis

## Dependencies

- **langchain**: Framework for AI agents
- **pandas**: Data manipulation
- **numpy**: Numerical computing
- **scikit-learn**: Machine learning
- **chromadb**: Vector database for RAG
- **openai**: LLM API access
- **python-dotenv**: Environment variable management

## License

Open source - use and modify as needed.
