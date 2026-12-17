from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field, ValidationError
from typing import Optional
from devtools import pprint

from dotenv import load_dotenv

load_dotenv()


class Input(BaseModel):
    bug_id: str = Field(description="Unique id that identifies the bug object")
    date: str = Field(description="The date of bug creation", format="YYYY-MM-DD")
    user_id: str = Field(
        description="Identificator of user id who has sent a bug report"
    )
    bug_code: int = Field(
        gt=99, le=599, description="The range of numbers where the error code may exist"
    )
    bug_text: str = Field(description="The text that was followed with the error code")
    note: Optional[str] = Field(
        description="The notes that user wished to add about for to reproduce the error and what they wanted to achive"
    )


class FixingStep(BaseModel):
    number: int = Field(description="The number of step to fix the problem")
    step: str = Field(
        description="Detailed explanation of what to do in this step to fix the problem"
    )


class Output(BaseModel):
    bug_id_reference: str = Field(
        description="Unique id that identifies the bug report that we have received"
    )
    affected_feature: str = Field(
        description="The description of which feature where broken and so far got in a path of a goal"
    )
    problem: Optional[str] = Field(
        description="The description of problem that was present in a feature"
    )
    fixing_steps: Optional[list[FixingStep]] = Field(
        description="List of steps that should be taken to fix the problem"
    )
    urgency: int = Field(
        gt=0,
        le=10,
        description="The urgebcy number from 1-10 to identify the urgency of bug fixing",
    )


model = init_chat_model("gpt-6-luna", model_provider="openai")
llm = model.with_structured_output(Output)

prompt_template_str = """
You are a helpful assistant

{input}
"""

prompt_template = PromptTemplate.from_template(prompt_template_str)


def get_response(input):
    prompt = prompt_template.format(input=input)
    response = llm.invoke(prompt)
    return response


bug = """  
    {
      "bug_id": "bcucboelcnbowi164dc6wdc4",
      "date": "2026-11-12",
      "user_id": "24edw1d54desd",
      "bug_code": 429,
      "bug_text": "Ran out of credits",
      "note": "I have sent a request to you ai chat, but it showed this error under propmt input"
    }
"""


try:
    validated = Input.model_validate_json(bug)
    pprint(get_response(bug))
except ValidationError as e:
    print(e)
