"""Main agent workflow for data analysis."""

import json
from typing import Optional, Any
from langchain.agents import Tool, initialize_agent, AgentType
from langchain_openai import ChatOpenAI
from config import (
    OPENAI_API_KEY, LLM_MODEL, TEMPERATURE, 
    MAX_TOKENS, AGENT_MAX_ITERATIONS
)
from agents.data_tools import (
    load_csv, explore_dataset, get_column_info, filter_data,
    aggregate_data, calculate_statistics, compute_correlation, sort_and_limit
)
from agents.analysis_tools import (
    perform_regression, perform_hypothesis_test, detect_outliers,
    categorical_analysis, cross_tabulation
)


class DataAnalysisAgent:
    """Agent for autonomous data analysis tasks."""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            openai_api_key=OPENAI_API_KEY,
            model_name=LLM_MODEL,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS
        )
        self.tools = self._create_tools()
        self.agent = None
        self.current_dataframe = None
        self._initialize_agent()
    
    def _create_tools(self) -> list:
        """Create tool definitions for the agent."""
        tools = [
            Tool(
                name="load_data",
                func=self._tool_load_data,
                description="Load a CSV file. Input: filepath (string)"
            ),
            Tool(
                name="explore_dataset",
                func=self._tool_explore_dataset,
                description="Get overview of the dataset. No input required."
            ),
            Tool(
                name="get_column_info",
                func=self._tool_get_column_info,
                description="Get detailed info about column(s). Input: column_name (optional, string)"
            ),
            Tool(
                name="filter_data",
                func=self._tool_filter_data,
                description="Filter data based on conditions. Input: JSON with column conditions"
            ),
            Tool(
                name="aggregate_data",
                func=self._tool_aggregate_data,
                description="Aggregate data by grouping. Input: JSON with group_by list and aggregations dict"
            ),
            Tool(
                name="calculate_statistics",
                func=self._tool_calculate_statistics,
                description="Calculate statistical summary. Input: optional comma-separated column names"
            ),
            Tool(
                name="compute_correlation",
                func=self._tool_compute_correlation,
                description="Compute correlation matrix. No input required."
            ),
            Tool(
                name="sort_and_limit",
                func=self._tool_sort_and_limit,
                description="Sort and limit data. Input: JSON with column, limit, ascending"
            ),
            Tool(
                name="detect_outliers",
                func=self._tool_detect_outliers,
                description="Detect outliers in a column. Input: JSON with column, method (iqr/zscore)"
            ),
            Tool(
                name="categorical_analysis",
                func=self._tool_categorical_analysis,
                description="Analyze categorical column. Input: column_name"
            ),
        ]
        
        return tools
    
    def _initialize_agent(self):
        """Initialize the agent with tools."""
        self.agent = initialize_agent(
            tools=self.tools,
            llm=self.llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True,
            max_iterations=AGENT_MAX_ITERATIONS,
            handle_parsing_errors=True
        )
    
    # Tool wrappers
    def _tool_load_data(self, filepath: str) -> str:
        """Load CSV and store reference."""
        try:
            self.current_dataframe = load_csv(filepath)
            return f"Successfully loaded data from {filepath}. Shape: {self.current_dataframe.shape}"
        except Exception as e:
            return f"Error loading data: {str(e)}"
    
    def _tool_explore_dataset(self, _: Optional[str] = None) -> str:
        """Explore current dataset."""
        if self.current_dataframe is None:
            return "No dataset loaded. Please load data first."
        
        try:
            info = explore_dataset(self.current_dataframe)
            return json.dumps(info, indent=2, default=str)
        except Exception as e:
            return f"Error exploring dataset: {str(e)}"
    
    def _tool_get_column_info(self, column: Optional[str] = None) -> str:
        """Get column information."""
        if self.current_dataframe is None:
            return "No dataset loaded. Please load data first."
        
        try:
            info = get_column_info(self.current_dataframe, column)
            return json.dumps(info, indent=2, default=str)
        except Exception as e:
            return f"Error getting column info: {str(e)}"
    
    def _tool_filter_data(self, conditions_json: str) -> str:
        """Filter data based on conditions."""
        if self.current_dataframe is None:
            return "No dataset loaded. Please load data first."
        
        try:
            conditions = json.loads(conditions_json)
            filtered = filter_data(self.current_dataframe, conditions)
            return f"Filtered data shape: {filtered.shape}. First few rows:\n{filtered.head().to_string()}"
        except Exception as e:
            return f"Error filtering data: {str(e)}"
    
    def _tool_aggregate_data(self, agg_json: str) -> str:
        """Aggregate data."""
        if self.current_dataframe is None:
            return "No dataset loaded. Please load data first."
        
        try:
            agg_config = json.loads(agg_json)
            group_by = agg_config.get("group_by", [])
            aggregations = agg_config.get("aggregations", {})
            
            result = aggregate_data(self.current_dataframe, group_by, aggregations)
            return result.to_string()
        except Exception as e:
            return f"Error aggregating data: {str(e)}"
    
    def _tool_calculate_statistics(self, columns: Optional[str] = None) -> str:
        """Calculate statistics."""
        if self.current_dataframe is None:
            return "No dataset loaded. Please load data first."
        
        try:
            col_list = None
            if columns:
                col_list = [c.strip() for c in columns.split(",")]
            
            stats = calculate_statistics(self.current_dataframe, col_list)
            return json.dumps(stats, indent=2, default=str)
        except Exception as e:
            return f"Error calculating statistics: {str(e)}"
    
    def _tool_compute_correlation(self, _: Optional[str] = None) -> str:
        """Compute correlation matrix."""
        if self.current_dataframe is None:
            return "No dataset loaded. Please load data first."
        
        try:
            corr = compute_correlation(self.current_dataframe)
            return json.dumps(corr, indent=2, default=str)
        except Exception as e:
            return f"Error computing correlation: {str(e)}"
    
    def _tool_sort_and_limit(self, sort_json: str) -> str:
        """Sort and limit data."""
        if self.current_dataframe is None:
            return "No dataset loaded. Please load data first."
        
        try:
            config = json.loads(sort_json)
            result = sort_and_limit(
                self.current_dataframe,
                config["column"],
                config.get("limit", 10),
                config.get("ascending", False)
            )
            return result.to_string()
        except Exception as e:
            return f"Error sorting data: {str(e)}"
    
    def _tool_detect_outliers(self, outlier_json: str) -> str:
        """Detect outliers."""
        if self.current_dataframe is None:
            return "No dataset loaded. Please load data first."
        
        try:
            from agents.analysis_tools import detect_outliers
            config = json.loads(outlier_json)
            result = detect_outliers(
                self.current_dataframe,
                config["column"],
                config.get("method", "iqr"),
                config.get("threshold", 1.5)
            )
            return json.dumps(result, indent=2, default=str)
        except Exception as e:
            return f"Error detecting outliers: {str(e)}"
    
    def _tool_categorical_analysis(self, column: str) -> str:
        """Analyze categorical column."""
        if self.current_dataframe is None:
            return "No dataset loaded. Please load data first."
        
        try:
            result = categorical_analysis(self.current_dataframe, column)
            return json.dumps(result, indent=2, default=str)
        except Exception as e:
            return f"Error analyzing categorical data: {str(e)}"
    
    def analyze(self, query: str) -> str:
        """Run agent analysis on query."""
        try:
            result = self.agent.run(query)
            return result
        except Exception as e:
            return f"Error during analysis: {str(e)}"
