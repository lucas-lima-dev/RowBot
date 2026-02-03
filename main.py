"""
RowBot - An intelligent agent for analyzing data using LangChain and OpenAI
"""

import os
from langchain.agents import AgentType, initialize_agent
from langchain.llms import OpenAI
from langchain.tools import Tool


def main():
    """Main entry point for RowBot"""
    print("🤖 RowBot - Data Analysis Agent")
    print("=" * 40)
    
    # Check for OpenAI API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  Warning: OPENAI_API_KEY environment variable not set")
        print("Please set your OpenAI API key:")
        print("  export OPENAI_API_KEY='your-api-key-here'")
        return
    
    print("✅ OpenAI API key found")
    print("\nRowBot is ready to analyze data!")
    # TODO: Implement data analysis agent logic


if __name__ == "__main__":
    main()
