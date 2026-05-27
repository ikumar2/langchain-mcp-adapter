import asyncio
from dotenv import load_dotenv
import os
import sys
from pathlib import Path
import logging

# logging.basicConfig(level=logging.DEBUG)

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from langchain_core.messages import HumanMessage
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI 


load_dotenv()  # Load environment variables from .env file
print(os.getenv("OPENAI_API_KEY"))  # Print the OPENAI_API_KEY to verify it's loaded

print("Hello from langchain-mcp-adpater!")

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite",
                             temperature=0.1,
                             max_tokens=None,
                             max_retries=2,
                             timeout=10,
                             api_key=os.getenv("OPENAI_API_KEY"))

ROOT = Path(__file__).resolve().parent
server_script = ROOT / "servers" / "math_server.py"
venv_python = ROOT / ".venv" / "bin" / "python"
python_exec = str(venv_python) if venv_python.exists() else sys.executable

print("spawning server with:", python_exec, str(server_script))

stdio_server_params = StdioServerParameters(
    command=python_exec,
    args=["-u", str(server_script)],
    env={**dict(os.environ), "PYTHONUNBUFFERED": "1"},
    cwd=str(ROOT),
)

async def main():
    async with stdio_client(stdio_server_params) as (read, write):
       async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("MCP session initialized with tools:")
            tools = await load_mcp_tools(session)
            print(tools)
            agent = create_agent(llm, tools)

            result = await agent.ainvoke({ "messages": [HumanMessage(content="What is 2 + 3 * 10 ?")]})
            print(result["messages"][-1].content)

if __name__ == "__main__":
   asyncio.run(main())
