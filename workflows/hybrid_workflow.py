"""Hybrid workflow combining Agent and RAG."""

from typing import Optional
from workflows.agent_workflow import DataAnalysisAgent
from retrievers.rag_setup import create_retriever, search_documents
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from config import OPENAI_API_KEY, LLM_MODEL, TEMPERATURE


class HybridAnalysisWorkflow:
    """Combines agent capabilities with RAG for enhanced analysis."""
    
    def __init__(self, enable_rag: bool = False):
        self.agent = DataAnalysisAgent()
        self.retriever = None
        self.llm = ChatOpenAI(
            openai_api_key=OPENAI_API_KEY,
            model_name=LLM_MODEL,
            temperature=TEMPERATURE
        )
        
        if enable_rag:
            try:
                self.retriever = create_retriever(use_existing=True)
                print("RAG enabled for analysis")
            except ValueError:
                print("No existing RAG store found. RAG disabled.")
    
    def _retrieve_context(self, query: str) -> str:
        """Retrieve relevant context from RAG."""
        if self.retriever is None:
            return ""
        
        try:
            docs = search_documents(self.retriever, query, k=3)
            context = "\n\n".join([f"[Source] {doc.metadata.get('source', 'Unknown')}\n{doc.page_content}" 
                                  for doc in docs])
            return context
        except Exception as e:
            print(f"Error retrieving context: {e}")
            return ""
    
    def analyze(self, query: str, include_rag: bool = True) -> dict:
        """
        Run analysis using agent with optional RAG context.
        
        Args:
            query: Analysis query
            include_rag: Whether to retrieve RAG context
        
        Returns:
            Dictionary with analysis results and sources
        """
        result = {
            "query": query,
            "agent_analysis": "",
            "rag_context": "",
            "combined_insights": ""
        }
        
        # Get RAG context if enabled
        if include_rag and self.retriever:
            rag_context = self._retrieve_context(query)
            result["rag_context"] = rag_context
        
        # Run agent analysis
        agent_analysis = self.agent.analyze(query)
        result["agent_analysis"] = agent_analysis
        
        # Combine insights if RAG provided context
        if result["rag_context"]:
            combined_prompt = f"""
Based on the following analysis and reference materials, provide enhanced insights:

ANALYSIS RESULTS:
{agent_analysis}

REFERENCE MATERIALS:
{result["rag_context"]}

Provide a comprehensive summary that combines the analysis with relevant reference materials.
"""
            combined = self.llm.predict(combined_prompt)
            result["combined_insights"] = combined
        
        return result
    
    def load_data(self, filepath: str) -> str:
        """Load data through agent."""
        return self.agent._tool_load_data(filepath)
