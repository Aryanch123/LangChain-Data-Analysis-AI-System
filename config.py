"""Configuration for the data analysis AI system."""

import os
from dotenv import load_dotenv

load_dotenv()

# LLM Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-3.5-turbo")
TEMPERATURE = 0.7
MAX_TOKENS = 2000

# Agent Configuration
AGENT_MAX_ITERATIONS = 10
AGENT_TIMEOUT = 60

# RAG Configuration
VECTOR_DB_PATH = "./retrievers/chroma_db"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
RETRIEVAL_K = 5

# Data Configuration
DATA_DIR = "./data"
PROCESSED_DIR = "./processed"
