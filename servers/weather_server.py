from fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get weather for location."""
    print(f"Received request for weather in {location}")
    print(f"It is cool in {location}")
    return "It's always cool in Chicago!"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")