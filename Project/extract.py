from dotenv import load_dotenv 
from openai import OpenAI

load_dotenv()
client = OpenAI()

from job_postings import JobPosting

posting = """
Forward Deployed Engineer, GenAI - Nimbus Labs

About the role:
You'll sit with our enterprise customers and turn messy business problems into
working AI systems. You'll lead a pod of 3 engineers and own delivery end to end.
We're looking for 7+ years building production software, ideally with some time
in a customer-facing role.

What you'll work with:
Python, FastAPI, LangGraph, Postgres, Kafka, AWS (Bedrock, Lambda), Docker.

What we need from you:
- Strong system design and API design
- Comfortable talking to execs and explaining tradeoffs
- Experience shipping LLM features (RAG, evals, prompt design)
- Mentoring and code review

Location: Bengaluru office, Tue-Thu in person, rest from home.
"""

results = client.chat.completions.parse(model = "gpt-4o-mini", 
                                        messages=[{"role":"system","content":"Extract this job posting into the schema. Use unknown if a field isn't stated. Give skills as short names, one to three words, like system design. Split the stack into single tools."},
                                                  {"role":"user","content":posting}],
                                                  response_format=JobPosting)
print(results.choices[0].message.parsed)