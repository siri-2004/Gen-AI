from mcp.server.fastmcp import FastMCP
import requests
from datetime import datetime


## Initialize MCP Server
mcp = FastMCP("My 10 Tools Server")

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract two numbers."""
    return a - b

@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

@mcp.tool()
def current_time() -> str:
    """Return the current time as a string."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@mcp.tool()
def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"

@mcp.tool()
def get_weather(city: str) -> dict:
    """Get current temperature, feels-like temperature and weather conditions."""

    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    data = response.json()
    current = data["current_condition"][0]

    return {
        "city": city,
        "temperature": current["temp_C"],
        "feels_like": current["FeelsLikeC"],
        "weather": current["weatherDesc"][0]["value"]
    }

# Start MCP Server
if __name__ == "__main__":
    mcp.run(transport="streamable-http")