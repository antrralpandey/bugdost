# BugDost 🐞 — Mera QA Study Agent

![BugDost demo output](assets/output.png)

**By Antrral Pandey** · AI & Machine Learning, Indrashil University
AWS Student AI Bootcamp, Webinar 4 project:
*"Beyond Chatbots: Build Tool-Using AI Agents with Strands Agents and MCP"*
https://www.youtube.com/watch?v=JZB1Do600hs

> **"Chatbot jawab deta hai, agent kaam bhi karta hai."**

## Maine ye kyun banaya

Main manual QA seekh raha hu aur saath me StudyShare bhi banata hu.
Roz ke kaam me mujhe teen cheezein baar-baar chahiye hoti thi — apne notes
me se jawab, bug ki severity/priority decide karna, aur saaf defect report
likhna. Webinar 4 dekhne ke baad samajh aaya ki ye sab ek **tool-using agent**
kar sakta hai. Isliye maine apne hi workflow ke tools banaye aur unhe
Strands agent + MCP server dono se jod diya. Naam bhi wahi rakha jo kaam hai —
**BugDost**, bugs me madad karne wala dost.

## Mere design decisions

1. **Pehle local demo, phir AWS.** Seekhne ke liye bill nahi lagna chahiye,
   isliye `demo.py` bina LLM ke tool-calling ka flow dikhata hai.
2. **Tools mere real kaam se liye hain**, generic calculator/weather nahi —
   notes search, severity helper, defect report, quiz, study plan.
3. **Ek hi tools, teen jagah.** Wahi functions demo me, Strands `@tool` me,
   aur MCP server me use hote hain. MCP ka matlab hi ye hai — tool ek baar
   banao, koi bhi AI app use kar le.
4. **Guess nahi karega.** Notes me jawab na mile toh BugDost saaf bolta hai.
   QA me bhi yahi seekha hai — evidence nahi toh claim nahi.

## BugDost kya-kya kar sakta hai

| Tool | Kaam |
|---|---|
| `search_my_notes` | Mere study notes se jawab, source ke saath |
| `severity_priority_helper` | Bug ki severity/priority + reason |
| `defect_report_writer` | Mere format me ready defect report |
| `quiz_banao` | Topic par practice quiz |
| `study_plan_banao` | Day-wise practical study plan |

Ek request me kai tools chain ho sakte hain, jaise:
*"Regression testing samjhao, quiz banao aur 3 din ka plan do"*
→ notes search → quiz → study plan, teeno step-by-step.

## Chalao

### 1. Local demo (zero cost, kuch install nahi karna)

```bash
python3 demo.py "Regression testing samjhao, quiz banao aur 3 din ka plan do"
python3 demo.py "Login page blank aa raha hai, severity batao"
```

### 2. Tests

```bash
python3 -m unittest discover tests -v
```

### 3. Real agent — Strands + MCP (AWS Bedrock model)

> ⚠️ Iske liye AWS account, Bedrock model access aur credentials chahiye.
> Model calls par cost lag sakta hai — pehle billing alert set karo.

```bash
pip install strands-agents mcp
aws configure
python3 agent.py "Regression testing samjhao, phir usi par quiz banao"
```

`agent.py` me Strands ka `Agent` mere `@tool` functions ke saath-saath
`mcp_server.py` ko MCPClient se connect karke uske tools bhi use karta hai.
Model khud decide karta hai kaunsa tool kab call karna hai — yehi
"tool-using agent" hai, sirf chatbot nahi.

### 4. Sirf MCP server (kisi bhi MCP client ke liye)

```bash
pip install mcp
python3 mcp_server.py   # stdio mode, MCP client khud start karta hai
```

## Files

| File | Kya hai |
|---|---|
| `tools.py` | Mere 5 tools ka asli logic |
| `demo.py` | Bina LLM ke agent flow demo |
| `agent.py` | Strands Agents SDK + MCPClient (real agent) |
| `mcp_server.py` | MCP server — tools ko standard protocol se expose karta hai |
| `docs/` | Mere study notes jinse BugDost jawab deta hai |
| `tests/` | Tools ke tests |

## Aage kya add karunga

- [ ] StudyShare ke real semester notes/PDFs se connect karna (Webinar 3 wala
      Bedrock Knowledge Bases project iske saath jodunga)
- [ ] Screenshot dekhkar defect report ka draft banana
- [ ] AWS Documentation MCP server jodna, taaki BugDost AWS ke sawalon ke
      jawab official docs se de
- [ ] Apne QA practice defects (dasinfomedia) ko notes me add karke
      interview practice mode banana

---
*Antrral Pandey · Builder alias @antrralpandey · AWS Student AI Bootcamp 2026*
