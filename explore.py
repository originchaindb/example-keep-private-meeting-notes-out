from originchain import Client
from run import QUESTIONS

with Client.from_env() as db:
    first, facts = [db.sql.run(q).rows for q in QUESTIONS]
from model import draft
question = 'Which floor is the studio on?'
evidence = " ".join(r["body"] for r in facts)
print("Evidence", facts)
answer = draft(question, evidence) if evidence else "No matching note"
print("Draft for human review", answer)
# A draft can omit an entire fact. Test each required clue in this fixture.
required = ['two']
missing = [clue for clue in required if clue not in answer.lower()]
if missing:
    print("Incomplete draft. Keep for review. Missing clues", missing)
    for row in facts:
        print(row.get("id") or row.get("origin"), row["body"])
