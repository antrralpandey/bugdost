"""
BugDost MCP Server.

MCP (Model Context Protocol) ek standard tareeka hai jisse koi bhi AI app
mere tools ko use kar sakta hai - bina mera code copy kiye. Ye server mere
QA/study tools ko MCP tools ke roop me expose karta hai.

Chalane ke liye (stdio mode, MCP client khud start karta hai):
  pip install mcp
  python3 mcp_server.py
"""

try:  # mcp 2.x
    from mcp.server.mcpserver import MCPServer as Server
except ImportError:  # mcp 1.x
    from mcp.server.fastmcp import FastMCP as Server

from tools import (
    defect_report_writer as _defect_report_writer,
    quiz_banao as _quiz_banao,
    search_my_notes as _search_my_notes,
    severity_priority_helper as _severity_priority_helper,
    study_plan_banao as _study_plan_banao,
)

mcp = Server(
    "bugdost",
    instructions=(
        "BugDost by Antrral Pandey - QA study tools: notes search, "
        "severity/priority help, defect reports, quiz aur study plan."
    ),
)


@mcp.tool()
def search_my_notes(question: str) -> str:
    """Antrral ke study notes me se question se related hissa dhundho, source ke saath."""
    return _search_my_notes(question)


@mcp.tool()
def severity_priority_helper(issue: str) -> str:
    """Kisi bug ke liye severity aur priority suggest karo, reason ke saath."""
    return _severity_priority_helper(issue)


@mcp.tool()
def defect_report_writer(title: str, steps: str, expected: str, actual: str) -> str:
    """Antrral ke format me ek saaf defect report banao."""
    return _defect_report_writer(title, steps, expected, actual)


@mcp.tool()
def quiz_banao(topic: str, questions: int = 3) -> str:
    """Topic par notes se practice quiz banao."""
    return _quiz_banao(topic, questions)


@mcp.tool()
def study_plan_banao(topic: str, days: int = 3) -> str:
    """Topic seekhne ka chhota day-wise practical plan banao."""
    return _study_plan_banao(topic, days)


if __name__ == "__main__":
    mcp.run()
