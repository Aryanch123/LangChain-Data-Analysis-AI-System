"""Main entry point for the data analysis system."""

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from workflows.hybrid_workflow import HybridAnalysisWorkflow
import argparse


def main():
    """Run the data analysis system."""
    parser = argparse.ArgumentParser(description="Data Analysis AI Agent")
    parser.add_argument("--data", type=str, help="Path to CSV file to load")
    parser.add_argument("--query", type=str, help="Analysis query")
    parser.add_argument("--no-rag", action="store_true", help="Disable RAG functionality")
    parser.add_argument("--interactive", action="store_true", help="Run in interactive mode")
    
    args = parser.parse_args()
    
    # Initialize workflow
    print("🔧 Initializing Data Analysis Workflow...")
    workflow = HybridAnalysisWorkflow(enable_rag=not args.no_rag)
    
    # Load data if provided
    if args.data:
        print(f"\n📊 Loading data from {args.data}...")
        load_result = workflow.load_data(args.data)
        print(load_result)
    
    # Run query if provided
    if args.query:
        print(f"\n🔍 Analyzing: {args.query}")
        result = workflow.analyze(args.query, include_rag=not args.no_rag)
        
        print("\n" + "="*80)
        print("AGENT ANALYSIS")
        print("="*80)
        print(result["agent_analysis"])
        
        if result["rag_context"]:
            print("\n" + "="*80)
            print("REFERENCE CONTEXT")
            print("="*80)
            print(result["rag_context"])
        
        if result["combined_insights"]:
            print("\n" + "="*80)
            print("COMBINED INSIGHTS")
            print("="*80)
            print(result["combined_insights"])
    
    # Interactive mode
    if args.interactive or (not args.data and not args.query):
        print("\n🚀 Entering interactive mode...")
        print("Commands: 'load <filepath>', 'analyze <query>', 'exit'")
        
        while True:
            try:
                user_input = input("\n> ").strip()
                
                if user_input.lower() == "exit":
                    print("Goodbye!")
                    break
                
                elif user_input.lower().startswith("load"):
                    filepath = user_input[5:].strip()
                    result = workflow.load_data(filepath)
                    print(result)
                
                elif user_input.lower().startswith("analyze"):
                    query = user_input[8:].strip()
                    print("\n🔍 Analyzing...")
                    result = workflow.analyze(query, include_rag=not args.no_rag)
                    print(result["agent_analysis"])
                    
                    if result["combined_insights"]:
                        print("\nCombined Insights:")
                        print(result["combined_insights"])
                
                else:
                    print("Unknown command. Use 'load <filepath>' or 'analyze <query>'")
            
            except KeyboardInterrupt:
                print("\n\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")


if __name__ == "__main__":
    main()
