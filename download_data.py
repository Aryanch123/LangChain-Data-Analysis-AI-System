"""Download public datasets for testing."""

import os
import urllib.request
import pandas as pd
from pathlib import Path


def download_titanic_dataset():
    """Download Titanic dataset from seaborn/kaggle-style source."""
    data_dir = Path("./data")
    data_dir.mkdir(exist_ok=True)
    
    filepath = data_dir / "titanic.csv"
    
    if filepath.exists():
        print(f"✓ Titanic dataset already exists at {filepath}")
        return filepath
    
    print("📥 Downloading Titanic dataset...")
    
    # Try to fetch from seaborn's built-in data source
    try:
        import seaborn as sns
        df = sns.load_dataset('titanic')
        df.to_csv(filepath, index=False)
        print(f"✓ Titanic dataset saved to {filepath}")
        return filepath
    except Exception as e:
        print(f"Note: Could not fetch via seaborn: {e}")
        print("Manual installation:")
        print("  1. Visit: https://www.kaggle.com/datasets/titanic")
        print("  2. Download titanic.csv")
        print(f"  3. Place in: {filepath}")
        return None


def download_weather_dataset():
    """Download weather dataset."""
    data_dir = Path("./data")
    data_dir.mkdir(exist_ok=True)
    
    filepath = data_dir / "weather.csv"
    
    if filepath.exists():
        print(f"✓ Weather dataset already exists at {filepath}")
        return filepath
    
    print("📥 Weather dataset not yet configured")
    print("To add weather data:")
    print("  1. Visit: https://www.kaggle.com/datasets/mrmorj/weather-data-by-location")
    print(f"  2. Download and place in: {filepath}")
    
    return None


def create_sample_data():
    """Create sample dataset for testing."""
    data_dir = Path("./data")
    data_dir.mkdir(exist_ok=True)
    
    # Create simple test dataset
    sample_data = {
        'ID': range(1, 101),
        'Age': [20 + i % 50 for i in range(100)],
        'Salary': [30000 + i * 500 for i in range(100)],
        'Department': ['Sales' if i % 3 == 0 else 'Engineering' if i % 3 == 1 else 'HR' for i in range(100)],
        'Experience': [i % 20 for i in range(100)],
    }
    
    df = pd.DataFrame(sample_data)
    filepath = data_dir / "sample.csv"
    df.to_csv(filepath, index=False)
    print(f"✓ Sample dataset created at {filepath}")
    return filepath


if __name__ == "__main__":
    print("🚀 Data Downloader for Data Analysis AI System\n")
    
    print("1. Titanic Dataset (Main)")
    titanic_path = download_titanic_dataset()
    
    print("\n2. Weather Dataset (Optional)")
    weather_path = download_weather_dataset()
    
    print("\n3. Sample Dataset (For Testing)")
    sample_path = create_sample_data()
    
    print("\n✅ Data setup complete!")
    print("\nYou can now run the agent:")
    if titanic_path:
        print(f"  python main.py --data {titanic_path} --query 'Analyze survival rates'")
    else:
        print(f"  python main.py --data ./data/sample.csv --query 'Summarize employee data'")
