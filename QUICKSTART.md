# Quick Start Guide

## Setup (First Time Only)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure OpenAI API Key
Create a `.env` file in the project root:
```
OPENAI_API_KEY=sk-your-api-key-here
LLM_MODEL=gpt-3.5-turbo
```

Or copy from template:
```bash
cp .env.example .env
# Edit .env with your OpenAI API key
```

### 3. Get Sample Data
Sample data is already in `./data/sample.csv`

To use Titanic dataset:
```bash
# Download from Kaggle: https://www.kaggle.com/datasets/titanic
# Place titanic.csv in ./data/
```

## Running the System

### Option 1: Interactive Mode
```bash
python main.py --interactive
```

Then use commands:
- `load ./data/sample.csv` - Load CSV file
- `analyze what is the average salary?` - Ask questions
- `exit` - Quit

### Option 2: Direct Query
```bash
python main.py --data ./data/sample.csv --query "Show me employees by department"
```

### Option 3: Agent Only (No RAG)
```bash
python main.py --data ./data/sample.csv --query "Analyze salary distribution" --no-rag
```

## Example Queries

**Data Exploration:**
- "What does this dataset look like?"
- "Show me the columns and data types"
- "How many missing values are there?"

**Analysis:**
- "What is the average salary by department?"
- "Find outliers in the salary column"
- "Show me the top 10 highest salaries"
- "Calculate correlation between age and salary"

**Insights:**
- "Analyze the relationship between experience and salary"
- "What percentage of employees are in each department?"

## Testing

Run the test suite to verify everything works:
```bash
python test_system.py
```

## Project Structure

- `main.py` - Entry point
- `config.py` - Configuration settings
- `agents/data_tools.py` - Data loading and exploration
- `agents/analysis_tools.py` - Statistical analysis
- `workflows/agent_workflow.py` - Agent implementation
- `workflows/hybrid_workflow.py` - Combined agent + RAG
- `retrievers/rag_setup.py` - Vector database setup
- `data/` - Dataset directory

## Troubleshooting

**Error: "OPENAI_API_KEY not set"**
- Solution: Add your API key to `.env` file

**Error: "No dataset loaded"**
- Solution: Load data with `load` command first

**Agent takes too long**
- Solution: Set shorter max_iterations in `config.py` (default: 10)

## Next Steps

1. Download Titanic dataset from Kaggle
2. Add analysis examples to `examples/` for RAG
3. Customize agent tools in `agents/`
4. Adjust prompts in `prompts/system_prompts.py`
5. Run production analysis queries

## Support

Check README.md for detailed documentation.
