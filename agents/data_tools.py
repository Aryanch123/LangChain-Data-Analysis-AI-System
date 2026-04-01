"""Data loading and exploration tools for the agent."""

import os
import pandas as pd
import numpy as np
from typing import Optional, List, Dict, Any
from pathlib import Path


def load_csv(filepath: str) -> pd.DataFrame:
    """Load a CSV file into a pandas DataFrame."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    df = pd.read_csv(filepath)
    return df


def explore_dataset(df: pd.DataFrame) -> Dict[str, Any]:
    """Get comprehensive overview of a dataset."""
    exploration = {
        "shape": df.shape,
        "columns": list(df.columns),
        "dtypes": df.dtypes.to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "missing_percentage": (df.isnull().sum() / len(df) * 100).to_dict(),
        "duplicate_rows": df.duplicated().sum(),
        "memory_usage_mb": df.memory_usage(deep=True).sum() / 1024 / 1024,
    }
    
    # Add summary statistics for numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        exploration["numeric_summary"] = df[numeric_cols].describe().to_dict()
    
    # Add categorical info
    categorical_cols = df.select_dtypes(include=['object']).columns
    if len(categorical_cols) > 0:
        exploration["categorical_info"] = {
            col: df[col].nunique() for col in categorical_cols
        }
    
    return exploration


def get_column_info(df: pd.DataFrame, column: Optional[str] = None) -> Dict[str, Any]:
    """Get detailed information about one or more columns."""
    if column:
        if column not in df.columns:
            raise ValueError(f"Column '{column}' not found in DataFrame")
        cols_to_check = [column]
    else:
        cols_to_check = list(df.columns)
    
    info = {}
    for col in cols_to_check:
        col_data = {
            "dtype": str(df[col].dtype),
            "non_null_count": df[col].notna().sum(),
            "null_count": df[col].isnull().sum(),
            "unique_count": df[col].nunique(),
        }
        
        if df[col].dtype in [np.int64, np.float64]:
            col_data.update({
                "min": df[col].min(),
                "max": df[col].max(),
                "mean": df[col].mean(),
                "median": df[col].median(),
                "std": df[col].std(),
            })
        else:
            col_data["sample_values"] = df[col].dropna().unique()[:5].tolist()
        
        info[col] = col_data
    
    return info


def filter_data(
    df: pd.DataFrame, 
    conditions: Dict[str, Any]
) -> pd.DataFrame:
    """
    Filter DataFrame based on conditions.
    
    Example conditions:
    {
        "column_name": {"operator": "gt", "value": 50},  # Greater than
        "another_column": {"operator": "eq", "value": "specific_value"}  # Equals
    }
    """
    filtered_df = df.copy()
    
    for column, condition in conditions.items():
        if column not in df.columns:
            raise ValueError(f"Column '{column}' not found")
        
        operator = condition.get("operator", "eq")
        value = condition.get("value")
        
        if operator == "eq":
            filtered_df = filtered_df[filtered_df[column] == value]
        elif operator == "gt":
            filtered_df = filtered_df[filtered_df[column] > value]
        elif operator == "lt":
            filtered_df = filtered_df[filtered_df[column] < value]
        elif operator == "gte":
            filtered_df = filtered_df[filtered_df[column] >= value]
        elif operator == "lte":
            filtered_df = filtered_df[filtered_df[column] <= value]
        elif operator == "ne":
            filtered_df = filtered_df[filtered_df[column] != value]
        elif operator == "in":
            filtered_df = filtered_df[filtered_df[column].isin(value)]
        elif operator == "contains":
            filtered_df = filtered_df[filtered_df[column].str.contains(value, case=False)]
        else:
            raise ValueError(f"Unsupported operator: {operator}")
    
    return filtered_df


def aggregate_data(
    df: pd.DataFrame,
    group_by: List[str],
    aggregations: Dict[str, str]
) -> pd.DataFrame:
    """
    Aggregate data by grouping and applying aggregation functions.
    
    Example:
    aggregations = {
        "Age": "mean",
        "Fare": "sum",
        "PassengerId": "count"
    }
    """
    grouped = df.groupby(group_by).agg(aggregations)
    return grouped.reset_index()


def calculate_statistics(
    df: pd.DataFrame,
    columns: Optional[List[str]] = None
) -> Dict[str, Any]:
    """Calculate statistical summary for numeric columns."""
    if columns:
        df_subset = df[columns]
    else:
        df_subset = df.select_dtypes(include=[np.number])
    
    if df_subset.empty:
        return {"message": "No numeric columns found"}
    
    stats = {
        "mean": df_subset.mean().to_dict(),
        "median": df_subset.median().to_dict(),
        "std": df_subset.std().to_dict(),
        "min": df_subset.min().to_dict(),
        "max": df_subset.max().to_dict(),
        "quartiles": {
            col: {
                "25%": df_subset[col].quantile(0.25),
                "50%": df_subset[col].quantile(0.50),
                "75%": df_subset[col].quantile(0.75),
            }
            for col in df_subset.columns
        }
    }
    
    return stats


def compute_correlation(df: pd.DataFrame) -> Dict[str, Any]:
    """Compute correlation matrix for numeric columns."""
    numeric_df = df.select_dtypes(include=[np.number])
    
    if numeric_df.empty:
        return {"message": "No numeric columns found"}
    
    corr_matrix = numeric_df.corr()
    return corr_matrix.to_dict()


def sort_and_limit(
    df: pd.DataFrame,
    column: str,
    limit: int = 10,
    ascending: bool = False
) -> pd.DataFrame:
    """Sort DataFrame by column and return top N rows."""
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found")
    
    return df.sort_values(by=column, ascending=ascending).head(limit)
