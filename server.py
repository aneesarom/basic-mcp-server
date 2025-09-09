from mcp.server.fastmcp import FastMCP

mcp = FastMCP("calculator-server")

@mcp.tool()
def multiply(x: int | float, y: int | float) -> int | float:
    "Multiply x and y and gives output"
    return x*y