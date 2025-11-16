try:
    from mcp.server.fastmcp import FastMCP  # real implementation
    _USING_REAL_FASTMCP = True
except ImportError:
    # Fallback stub for environments where mcp.server.fastmcp is not installed.
    from typing import Callable, Any

    _USING_REAL_FASTMCP = False

    class FastMCP:
        def __init__(self, name: str):
            self.name = name

        def tool(self) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
            def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
                return func
            return decorator

        def resource(self, pattern: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
            def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
                return func
            return decorator

        def prompt(self) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
            def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
                return func
            return decorator

print(f"Using real FastMCP: {_USING_REAL_FASTMCP}")

mcp = FastMCP('Demo')

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b

@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Return a greeting message for the given name."""
    return f"Hello, {name}!"

@mcp.prompt()
def greet_user(name: str, style: str = "friendly") -> str:
    """Generate a greeting prompt"""
    styles = {
        "friendly": "Please write a warm, friendly greeting",
        "formal": "Please write a formal, professional greeting",
        "casual": "Please write a casual, relaxed greeting",
    }
    return f"{styles.get(style, styles['friendly'])} for someone named {name}."
  






def main() -> None:
    print("Hello from mcp-server-demo!")


if __name__ == "__main__":
    main()
