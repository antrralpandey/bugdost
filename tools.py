"""
BugDost ke tools - Antrral ke QA + study workflow ke hisaab se banaye gaye.

Idea simple hai: chatbot sirf jawab deta hai, agent kaam bhi karta hai.
Isliye BugDost ke paas chhote-chhote tools hain - notes search karna,
defect report likhna, quiz banana, study plan banana. Agent khud decide
karta hai ki kaunsa tool kab use karna hai.

Yehi functions teen jagah use hote hain:
  1. demo.py       - bina LLM ke local demo (tool-calling ka flow dikhata hai)
  2. agent.py      - Strands Agents SDK (@tool decorator)
  3. mcp_server.py - MCP server (koi bhi MCP client in tools ko use kar sakta hai)
"""

import re
from pathlib import Path

DOCS_DIR = Path(__file__).parent / "docs"

STOPWORDS = {
    "a", "an", "the", "is", "are", "what", "how", "why", "when", "where",
    "do", "does", "in", "on", "of", "to", "for", "and", "or", "with",
    "me", "my", "i", "you", "it", "this", "that", "kya", "hai", "hota",
    "kaise", "kyu", "batao", "samjhao", "banao", "do", "mujhe",
}


def _chunks():
    chunks = []
    for path in sorted(DOCS_DIR.glob("*.md")):
        for para in re.split(r"\n\s*\n", path.read_text(encoding="utf-8")):
            para = para.strip().lstrip("#").strip()
            if len(para) >= 40:
                chunks.append({"source": path.name, "text": para})
    return chunks


def search_my_notes(question: str) -> str:
    """Mere study notes me se question se related hissa dhundho, source ke saath."""
    words = [w for w in re.findall(r"[a-z0-9]+", question.lower())
             if w not in STOPWORDS and len(w) > 1]
    scored = []
    for chunk in _chunks():
        text = chunk["text"].lower()
        score = sum(text.count(w) for w in words)
        if score:
            scored.append((score, chunk))
    if not scored:
        return "Notes me is topic par kuch nahi mila. Pehle notes add karo, phir BugDost usi se jawab dega."
    scored.sort(key=lambda x: x[0], reverse=True)
    best = scored[0][1]
    return f"{best['text']}\n\n(Source: {best['source']})"


def severity_priority_helper(issue: str) -> str:
    """Kisi bug ke liye severity aur priority suggest karo, reason ke saath."""
    text = issue.lower()
    if any(w in text for w in ["crash", "data loss", "payment", "login nahi", "cannot login", "blank", "white screen"]):
        severity, priority = "Critical/High", "P1 - turant fix"
        reason = "User ka main kaam ruk raha hai, isliye impact bada hai."
    elif any(w in text for w in ["slow", "galat result", "wrong", "error", "broken", "kaam nahi"]):
        severity, priority = "Medium", "P2 - is sprint me fix"
        reason = "Feature chal raha hai lekin result/experience kharab hai."
    elif any(w in text for w in ["spelling", "color", "alignment", "spacing", "typo", "ui"]):
        severity, priority = "Low", "P3 - jab time mile"
        reason = "Dikhne me chhoti problem hai, kaam nahi ruk raha. Lekin home page par ho toh priority badha sakte ho."
    else:
        severity, priority = "Medium (confirm karna padega)", "P2/P3"
        reason = "Pehle ye check karo: kitne users affected hain aur workaround hai ya nahi."
    return f"Issue: {issue}\nSeverity: {severity}\nPriority: {priority}\nReason: {reason}"


def defect_report_writer(title: str, steps: str, expected: str, actual: str) -> str:
    """Mere format me ek saaf defect report banao jo interview me bhi dikha sakun."""
    return f"""Defect Report
-------------
Summary: {title}
Module: (yaha module ka naam likho, jaise Login / Home Page)
Status: New

Steps to Reproduce:
{steps}

Expected Result: {expected}
Actual Result: {actual}

Severity/Priority: {severity_priority_helper(title).splitlines()[1]} / {severity_priority_helper(title).splitlines()[2]}
Environment: (browser + device + URL likho)
Proof: (screenshot/video attach karo)

Note from Antrral: Report aisi likho ki developer bina puche bug reproduce kar le."""


def quiz_banao(topic: str, questions: int = 3) -> str:
    """Topic par mere notes se practice quiz banao (answers neeche chhupaye hain)."""
    notes = search_my_notes(topic)
    if notes.startswith("Notes me"):
        return notes
    templates = [
        f"Q1. {topic} kya hota hai? Apne words me 2 line me samjhao.",
        f"Q2. {topic} ka ek real example do jo tumne khud test kiya ho.",
        f"Q3. Interview me agar puchein '{topic} kyun important hai?' toh kya bologe?",
        f"Q4. {topic} me beginners sabse common galti kya karte hain?",
        f"Q5. {topic} ko ek line me define karo.",
    ]
    picked = templates[: max(1, min(questions, len(templates)))]
    return (
        f"{topic} Quiz (notes se banaya gaya)\n\n"
        + "\n".join(picked)
        + f"\n\n--- Revision ke liye notes ---\n{notes}"
    )


def study_plan_banao(topic: str, days: int = 3) -> str:
    """Topic seekhne ka chhota, practical day-wise plan banao."""
    days = max(1, min(days, 7))
    steps = [
        f"Day 1: {topic} ka concept notes se samjho, apne words me 5 line likho.",
        f"Day 2: {topic} ko ek real website/app par khud try karo, jo mila wo note karo.",
        f"Day 3: {topic} par quiz do aur interview ke liye 1-minute answer practice karo.",
        f"Day 4: {topic} ke 2 defect/test-case examples khud likho.",
        f"Day 5: Kisi dost ko {topic} samjhao - samjha paye toh concept pakka.",
        f"Day 6: {topic} ke common interview questions ki list banao.",
        f"Day 7: Full revision + apne notes update karo.",
    ]
    return f"{topic} - {days} din ka plan\n\n" + "\n".join(steps[:days])


TOOLS = {
    "search_my_notes": search_my_notes,
    "severity_priority_helper": severity_priority_helper,
    "defect_report_writer": defect_report_writer,
    "quiz_banao": quiz_banao,
    "study_plan_banao": study_plan_banao,
}
