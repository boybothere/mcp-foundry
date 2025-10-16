from fastmcp import FastMCP 

mcp = FastMCP(name = "Calculator")

@mcp.tool()
def add(a: float, b: float):
    """Add two numbers.
    args: a(float) : The first number.
        b (float) : The second number.

    returns: float: The addition of the two numbers.
    """
    return a + b;

@mcp.tool()
def subtract(a: float, b: float):
    """Subtract two numbers.
    args: a(float) : The first number.
        b (float) : The second number.

    returns: float: The subtraction of the two numbers.
    """
    return a - b

@mcp.tool()
def multiply(a: float, b: float):
    """Multiply two numbers.
    args: a(float) : The first number.
        b (float) : The second number.

    returns: float: The product of the two numbers.
    """
    return a * b

@mcp.tool()
def divide(a: float, b: float):
    """Divide two numbers.
    args: a(float) : The first number.
        b (float) : The second number.

    returns: float: The division of the two numbers.
    """
    return a / b

if __name__ == "__main__":
    mcp.run()