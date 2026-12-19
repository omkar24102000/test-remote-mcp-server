from fastmcp import FastMCP
import random

mcp = FastMCP("Local Demo Server")

@mcp.tool
def add_numbers(a: int, b: int) -> int:
    ''' add two numbers together '''
    return a + b

@mcp.tool
def roll_dice(n_dices: int) -> list[int]:
    ''' roll a dice with the given number of sides '''
    return [random.randint(1, 6) for _ in range(n_dices)]

if __name__ == "__main__":
    mcp.run()