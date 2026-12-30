"""
BugDost local demo - bina LLM, bina AWS bill.

Real agent me model decide karta hai kaunsa tool call karna hai.
Is demo me ek chhota rule-based planner wahi kaam karke dikhata hai,
taaki tumhe tool-calling ka flow samajh aaye. Har step print hota hai,
jaise agent soch raha ho.

Try karo:
  python3 demo.py "Regression testing samjhao, quiz banao aur 3 din ka plan do"
  python3 demo.py "Login page blank aa raha hai, severity batao"
  python3 demo.py
"""

import re
import sys

from tools import (
    defect_report_writer,
    quiz_banao,
    search_my_notes,
    severity_priority_helper,
    study_plan_banao,
)

BANNER = """
====================================================
  BugDost - Mera QA Study Agent
  by Antrral Pandey | Indrashil University
  "Chatbot jawab deta hai, agent kaam bhi karta hai."
====================================================
"""


def plan_and_run(request: str) -> None:
    text = request.lower()
    steps = []

    topic_match = re.search(
        r"(regression testing|smoke testing|severity|priority|feature freeze|"
        r"bedrock|knowledge bases|rag|defect|test case|studyshare)",
        text,
    )
    topic = topic_match.group(1).title() if topic_match else request

    days_match = re.search(r"(\d+)\s*(din|day)", text)
    days = int(days_match.group(1)) if days_match else 3

    if any(w in text for w in ["severity", "priority", "bug", "crash", "blank", "error"]):
        steps.append(("severity_priority_helper", lambda: severity_priority_helper(request)))
    if any(w in text for w in ["samjhao", "kya hai", "what is", "explain", "batao"]):
        steps.append(("search_my_notes", lambda: search_my_notes(request)))
    if "quiz" in text:
        steps.append(("quiz_banao", lambda: quiz_banao(topic)))
    if any(w in text for w in ["plan", "din ka", "study"]):
        steps.append(("study_plan_banao", lambda: study_plan_banao(topic, days)))
    if "report" in text:
        steps.append((
            "defect_report_writer",
            lambda: defect_report_writer(
                title=request,
                steps="1. Page kholo\n2. Wahi action karo jisme problem aayi",
                expected="Feature sahi kaam kare",
                actual="Problem dikhai di (details yaha likho)",
            ),
        ))
    if not steps:
        steps.append(("search_my_notes", lambda: search_my_notes(request)))

    print(BANNER)
    print(f"Tumne kaha: {request}\n")
    print(f"BugDost ka plan: {len(steps)} tool(s) use honge -> "
          + ", ".join(name for name, _ in steps))
    for i, (name, run) in enumerate(steps, 1):
        print(f"\n--- Step {i}: tool call -> {name} ---")
        print(run())
    print("\nHo gaya. Yehi kaam real mode me Strands agent khud decide karke karta hai (agent.py).")


if __name__ == "__main__":
    request = " ".join(sys.argv[1:]) or \
        "Regression testing samjhao, quiz banao aur 3 din ka plan do"
    plan_and_run(request)
