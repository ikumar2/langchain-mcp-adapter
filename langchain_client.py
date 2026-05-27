import asyncio
from dotenv import load_dotenv
import os
import sys
from pathlib import Path
import logging

from langchain import tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.messages import HumanMessage
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from requests import session
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()  # Load environment variables from .env file
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite",
                             temperature=0.1,
                             max_tokens=None,
                             max_retries=2,
                             timeout=10,
                             api_key=os.getenv("OPENAI_API_KEY"))


ROOT = Path(__file__).resolve().parent
math_server_script = ROOT / "servers" / "math_server.py"
venv_python = ROOT / ".venv" / "bin" / "python"
python_exec = str(venv_python) if venv_python.exists() else sys.executable


async def main():
    client = MultiServerMCPClient({
        "math": {
            "command": python_exec,
            "args": ["-u", str(math_server_script)],
            "env": {**dict(os.environ), "PYTHONUNBUFFERED": "1"},
            "cwd": str(ROOT),
            "transport": "stdio"
        },
        "weather": {
            "url": "http://localhost:8000/mcp",
            "transport": "streamable-http"
        }
    })
    tools = await client.get_tools()
    agent = create_agent(llm, tools)
    result = await agent.ainvoke({"messages": "What is 2 + 3 * 10 ?"})
    print(result["messages"][-1].content)
    result = await agent.ainvoke({"messages": "What is the weather in chicago?"})
    print(result["messages"][-1].content)

if __name__ == "__main__":
   asyncio.run(main())