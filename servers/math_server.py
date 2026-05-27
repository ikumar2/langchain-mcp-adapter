# Reference: https://docs.langchain.com/oss/python/langchain/mcp#model-context-protocol-mcp

from fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

if __name__ == "__main__":
    import sys, traceback
    try:
        mcp.run(transport="stdio")
    except Exception:
        traceback.print_exc(file=sys.stderr)
        raise