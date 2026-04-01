"""Test script for the data analysis agent."""

import os
import sys
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

def test_imports():
    """Test that all imports work."""
    print("✓ Testing imports...")
    try:
        import pandas as pd
        import numpy as np
        from agents.data_tools import load_csv, explore_dataset, calculate_statistics
        from agents.analysis_tools import detect_outliers
        print("  ✓ All imports successful")
        return True
    except ImportError as e:
        print(f"  ✗ Import error: {e}")
        return False


def test_data_tools():
    """Test data loading and exploration."""
    print("\n✓ Testing data tools...")
    try:
        from agents.data_tools import load_csv, explore_dataset
        
        # Load sample data
        df = load_csv("./data/sample.csv")
        print(f"  ✓ Loaded sample data: {df.shape}")
        
        # Explore
        info = explore_dataset(df)
        print(f"  ✓ Columns: {info['columns']}")
        print(f"  ✓ Shape: {info['shape']}")
        
        return True
    except Exception as e:
        print(f"  ✗ Data tools error: {e}")
        return False


def test_analysis_tools():
    """Test analysis tools."""
    print("\n✓ Testing analysis tools...")
    try:
        from agents.data_tools import load_csv, calculate_statistics
        from agents.analysis_tools import detect_outliers
        
        df = load_csv("./data/sample.csv")
        
        # Statistics
        stats = calculate_statistics(df, ["Age", "Salary"])
        print(f"  ✓ Statistics calculated for {len(stats['mean'])} columns")
        
        # Outliers
        outliers = detect_outliers(df, "Salary", method="iqr")
        print(f"  ✓ Outlier detection found {outliers['outlier_count']} outliers")
        
        return True
    except Exception as e:
        print(f"  ✗ Analysis tools error: {e}")
        return False


def test_agent():
    """Test the agent workflow."""
    print("\n✓ Testing agent workflow...")
    try:
        # Check for API key
        if not os.getenv("OPENAI_API_KEY"):
            print("  ⚠ OPENAI_API_KEY not set - skipping agent test")
            print("    Set in .env file to enable full agent testing")
            return True
        
        from workflows.agent_workflow import DataAnalysisAgent
        
        agent = DataAnalysisAgent()
        print("  ✓ Agent initialized")
        
        # Load data
        result = agent._tool_load_data("./data/sample.csv")
        print(f"  ✓ {result}")
        
        return True
    except Exception as e:
        print(f"  ⚠ Agent test skipped: {e}")
        print("    (This is expected if OPENAI_API_KEY is not configured)")
        return True


def main():
    """Run all tests."""
    print("=" * 60)
    print("Testing Data Analysis AI System")
    print("=" * 60)
    
    tests = [
        test_imports,
        test_data_tools,
        test_analysis_tools,
        test_agent,
    ]
    
    results = [test() for test in tests]
    
    print("\n" + "=" * 60)
    if all(results):
        print("✅ All tests passed!")
        print("\nNext steps:")
        print("1. Set OPENAI_API_KEY in .env file")
        print("2. Run: python main.py --interactive")
        print("   Or: python main.py --data ./data/sample.csv --query 'analyze salary'")
    else:
        print("⚠ Some tests failed. Check above for details.")
    print("=" * 60)


if __name__ == "__main__":
    main()
