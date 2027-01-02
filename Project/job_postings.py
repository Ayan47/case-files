from pydantic import BaseModel, ValidationError, Field
from typing import Literal

class JobPosting(BaseModel):
    # skills: list[str]
    seniority: Literal["junior", "mid", "senior", "unknown"]
    city: str | None = None
    work_mode: Literal["onsite", "hybrid", "remote", "unknown"]
    # stack: list[str]
    skills: list[str] = Field(
        description="Specific skills, 1 to 4 words each. Keep named techniques separate, e.g. 'RAG', 'evals', 'prompt design', not 'LLM features'."
    )
    stack: list[str] = Field(
        description="One tool or service per item. Split groups, e.g. 'AWS Bedrock', 'AWS Lambda', not 'AWS'."
    )

if __name__=="__main__":

    good = '{"skills": ["system design", "stakeholder management"], "seniority": "senior", "city": "Bengaluru", "work_mode": "hybrid", "stack": ["Python", "Kafka", "AWS"]}'
    print(JobPosting.model_validate_json(good))

    bad = '{"skills": "Python, AWS", "seniority": "Sr.", "work_mode": "WFH", "stack": []}'
    try:
        print(JobPosting.model_validate_json(bad))
    except ValidationError as e:
        for error in e.errors():
            print("Input: ",error.get('input'))
            print("Location: ",error.get('loc')[0])
            print("Message: ",error.get('msg'))