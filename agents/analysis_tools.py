"""Analysis tools for statistical operations and ML."""

import pandas as pd
import numpy as np
from typing import Dict, Any, List, Tuple, Optional
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from scipy import stats


def perform_regression(
    df: pd.DataFrame,
    target_column: str,
    feature_columns: List[str]
) -> Dict[str, Any]:
    """
    Perform simple linear regression analysis.
    
    Args:
        df: DataFrame containing data
        target_column: Name of target/dependent variable
        feature_columns: Names of feature/independent variables
    """
    # Remove rows with missing values in relevant columns
    analysis_cols = feature_columns + [target_column]
    df_clean = df[analysis_cols].dropna()
    
    if len(df_clean) < 2:
        return {"error": "Insufficient data for regression analysis"}
    
    X = df_clean[feature_columns].values
    y = df_clean[target_column].values
    
    # Fit model
    model = LinearRegression()
    model.fit(X, y)
    
    # Calculate R-squared
    r_squared = model.score(X, y)
    
    # Predictions and residuals
    y_pred = model.predict(X)
    residuals = y - y_pred
    mse = np.mean(residuals ** 2)
    rmse = np.sqrt(mse)
    
    result = {
        "r_squared": r_squared,
        "coefficients": dict(zip(feature_columns, model.coef_)),
        "intercept": model.intercept_,
        "mse": mse,
        "rmse": rmse,
        "observations": len(df_clean),
    }
    
    return result


def perform_hypothesis_test(
    df: pd.DataFrame,
    test_type: str,
    column1: str,
    column2: Optional[str] = None,
    alpha: float = 0.05
) -> Dict[str, Any]:
    """
    Perform statistical hypothesis tests.
    
    Supported tests:
    - t_test: Compare means of two groups
    - correlation: Test correlation between two variables
    - anova: Compare means across groups
    """
    if test_type == "t_test":
        if not column2:
            return {"error": "t_test requires two columns"}
        
        group1 = df[column1].dropna()
        group2 = df[column2].dropna()
        
        t_stat, p_value = stats.ttest_ind(group1, group2)
        
        return {
            "test": "Independent t-test",
            "t_statistic": t_stat,
            "p_value": p_value,
            "significant": p_value < alpha,
            "group1_mean": group1.mean(),
            "group2_mean": group2.mean(),
            "alpha": alpha,
        }
    
    elif test_type == "correlation":
        if not column2:
            return {"error": "correlation test requires two columns"}
        
        corr, p_value = stats.pearsonr(df[column1].dropna(), df[column2].dropna())
        
        return {
            "test": "Pearson correlation",
            "correlation": corr,
            "p_value": p_value,
            "significant": p_value < alpha,
            "alpha": alpha,
        }
    
    else:
        return {"error": f"Unsupported test type: {test_type}"}


def detect_outliers(
    df: pd.DataFrame,
    column: str,
    method: str = "iqr",
    threshold: float = 1.5
) -> Dict[str, Any]:
    """
    Detect outliers in a column using IQR or Z-score method.
    """
    data = df[column].dropna()
    
    if method == "iqr":
        Q1 = data.quantile(0.25)
        Q3 = data.quantile(0.75)
        IQR = Q3 - Q1
        
        lower_bound = Q1 - threshold * IQR
        upper_bound = Q3 + threshold * IQR
        
        outliers = data[(data < lower_bound) | (data > upper_bound)]
        
        return {
            "method": "IQR",
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "outlier_count": len(outliers),
            "outlier_percentage": (len(outliers) / len(data)) * 100,
            "outlier_indices": outliers.index.tolist(),
            "outlier_values": outliers.values.tolist(),
        }
    
    elif method == "zscore":
        z_scores = np.abs(stats.zscore(data))
        outliers = data[z_scores > threshold]
        
        return {
            "method": "Z-score",
            "threshold": threshold,
            "outlier_count": len(outliers),
            "outlier_percentage": (len(outliers) / len(data)) * 100,
            "outlier_indices": outliers.index.tolist(),
            "outlier_values": outliers.values.tolist(),
        }
    
    else:
        return {"error": f"Unsupported method: {method}"}


def categorical_analysis(
    df: pd.DataFrame,
    column: str
) -> Dict[str, Any]:
    """Analyze categorical column distribution."""
    value_counts = df[column].value_counts()
    total = len(df)
    
    analysis = {
        "unique_values": len(value_counts),
        "missing_count": df[column].isnull().sum(),
        "distribution": (value_counts / total).to_dict(),
        "value_counts": value_counts.to_dict(),
    }
    
    return analysis


def cross_tabulation(
    df: pd.DataFrame,
    column1: str,
    column2: str,
    normalize: bool = False
) -> Dict[str, Any]:
    """Create cross-tabulation between two categorical variables."""
    crosstab = pd.crosstab(df[column1], df[column2], normalize=normalize)
    
    return {
        "table": crosstab.to_dict(),
        "shape": crosstab.shape,
    }
