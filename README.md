# langchain-mcp-adpater

This project demonstrates how to connect LangChain agents to custom MCP (Model Context Protocol) servers using the `langchain-mcp-adapters` package. It includes a math server and a weather server, both exposing simple tools to the agent.

## Features

- **Math MCP Server**: Provides `add` and `multiply` tools.
- **Weather MCP Server**: Provides a `get_weather` tool (always returns "It's always cool in Chicago!").
- **LangChain Client**: Connects to both servers, loads tools, and invokes them using a Gemini LLM.

## Project Structure

```
.
├── langchain_client.py      # Main client connecting to MCP servers
├── main.py                  # Example of direct stdio MCP client usage
├── servers/
│   ├── math_server.py       # Math MCP server (stdio)
│   └── weather_server.py    # Weather MCP server (streamable-http)
├── pyproject.toml           # Project dependencies
├── .env                     # Environment variables (e.g., OPENAI_API_KEY)
└── README.md                # This file
```

## Requirements

- Python 3.12+
- See `pyproject.toml` for dependencies

## Setup

1. **Clone the repo and install dependencies:**
	```sh
	git clone <repo-url>
	cd langchain-mcp-adpater
	python3.12 -m venv .venv
	source .venv/bin/activate
	pip install -U pip
	pip install -e .
	```

2. **Set up your `.env` file:**
	```
	OPENAI_API_KEY=your_openai_or_gemini_api_key
	```

## Running the Servers

Open two terminals:

**Terminal 1: Math Server**
```sh
uv run servers/math_server.py
```

**Terminal 2: Weather Server**
```sh
uv run servers/weather_server.py
```

## Running the Client

With both servers running, in a third terminal:
```sh
uv run langchain_client.py
```

You should see the agent answer math and weather questions using the MCP tools.

## Configuration Notes

- The math server uses `stdio` transport.
- The weather server uses `streamable-http` transport and listens at `/mcp`.
- The client connects to both using the correct URLs and transport types.

## Example Output

```
32
It's always cool in Chicago!
```
