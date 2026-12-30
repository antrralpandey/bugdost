"""
BugDost - real agent mode (Strands Agents SDK + MCP).

Webinar 4 me jo sikhaya gaya, wahi yaha hai:
  - Strands Agents SDK se agent banta hai
  - @tool decorator se mere Python functions agent ke tools bante hain
  - MCPClient se agent mere MCP server (mcp_server.py) ke tools bhi use karta hai
  - Model khud decide karta hai kaunsa tool kab call karna hai

Default model provider Amazon Bedrock hai, isliye chahiye:
  pip install strands-agents mcp
  AWS credentials configured (aws configure)
  Bedrock me model access enabled

⚠️ Bedrock model calls par cost lag sakta hai. Pehle billing alert set karo.

Run:
  python3 agent.py "Regression testing samjhao, phir usi par quiz banao"
"""

import sys
from pathlib import Path

from strands import Agent, tool
from strands.tools.mcp import MCPClient
from mcp import StdioServerParameters, stdio_client

from tools import (
    defect_report_writer as _defect_report_writer,
    quiz_banao as _quiz_banao,
    search_my_notes as _search_my_notes,
    severity_priority_helper as _severity_priority_helper,
    study_plan_banao as _study_plan_banao,
)

SYSTEM_PROMPT = """
Tum BugDost ho - Antrral Pandey ka QA study agent.
Antrral Indrashil University me AI & Machine Learning padh raha hai,
manual QA seekh raha hai aur StudyShare website banata hai.

Tumhara kaam sirf jawab dena nahi hai - tools use karke kaam karna hai:
notes search karo, defect report likho, quiz banao, study plan banao.
Jawab simple Hinglish me do, jaise dost samjhata hai.
Notes me jawab na mile toh saaf bolo, guess mat karo.
""".strip()


@tool
def search_my_notes(question: str) -> str:
    """Antrral ke study notes me se question se related hissa dhundho, source ke saath.

    Args:
        question: User ka question ya topic.
    """
    return _search_my_notes(question)


@tool
def severity_priority_helper(issue: str) -> str:
    """Kisi bug ke liye severity aur priority suggest karo, reason ke saath.

    Args:
        issue: Bug ka short description.
    """
    return _severity_priority_helper(issue)


@tool
def defect_report_writer(title: str, steps: str, expected: str, actual: str) -> str:
    """Antrral ke format me ek saaf defect report banao.

    Args:
        title: Defect ka summary title.
        steps: Bug reproduce karne ke steps.
        expected: Expected result.
        actual: Actual result.
    """
    return _defect_report_writer(title, steps, expected, actual)


@tool
def quiz_banao(topic: str, questions: int = 3) -> str:
    """Topic par notes se practice quiz banao.

    Args:
        topic: Quiz ka topic.
        questions: Kitne questions chahiye (default 3).
    """
    return _quiz_banao(topic, questions)


@tool
def study_plan_banao(topic: str, days: int = 3) -> str:
    """Topic seekhne ka chhota day-wise practical plan banao.

    Args:
        topic: Seekhne wala topic.
        days: Kitne din ka plan (default 3).
    """
    return _study_plan_banao(topic, days)


def main():
    request = " ".join(sys.argv[1:]) or \
        "Regression testing samjhao, phir usi par quiz banao aur 3 din ka plan do"

    # MCP server ko agent se connect karo - uske tools bhi agent ko milenge.
    mcp_client = MCPClient(
        lambda: stdio_client(
            StdioServerParameters(
                command=sys.executable,
                args=[str(Path(__file__).parent / "mcp_server.py")],
            )
        )
    )

    with mcp_client:
        agent = Agent(
            system_prompt=SYSTEM_PROMPT,
            tools=[
                search_my_notes,
                severity_priority_helper,
                defect_report_writer,
                quiz_banao,
                study_plan_banao,
                *mcp_client.list_tools_sync(),
            ],
        )
        agent(request)


if __name__ == "__main__":
    main()
