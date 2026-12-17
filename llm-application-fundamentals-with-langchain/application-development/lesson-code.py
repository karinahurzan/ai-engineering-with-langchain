# Setup
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field
from typing import Optional
from c import pprint
from langchain_core.prompts import PromptTemplate

# Define the Pydantic model


class Opinion(BaseModel):
    topic: str = Field(description="The topic of the opinion")
    sentiment: str = Field(description="The sentiment of the opinion")
    problem: Optional[str] = Field(description="The problem of the opinion, if any.")
    suggested_solution: Optional[str] = Field(
        description="The suggested solution of the opinion, if any."
    )


class StructuredReview(BaseModel):
    review_id: str = Field(description="The ID of the review", pattern=r"^R\d{5}$")
    overall_sentiment: str = Field(description="The sentiment of the review")
    notable_phrases: list[str] = Field(description="The notable phrases of the review")
    opinions: list[Opinion] = Field(description="The opinions of the review")


def get_response(prompt_template_str, review):
    prompt_template = PromptTemplate.from_template(prompt_template_str)
    prompt = prompt_template.format(review=review)
    response = structured_llm.invoke(prompt)
    return response.text


llm = init_chat_model(model="gpt-6-luna", temperature=0, reasoning_effort="none")

# Create a structured LLM that returns validated Pydantic objects
structured_llm = llm.with_structured_output(StructuredReview)


# This is the schema that gets sent to the LLM
pprint(StructuredReview.model_json_schema())

# Define the Prompt Template
prompt_template_str = """
Given the following review:
{review}
Extract the following attributes from this review:
- The overall sentiment of the review (positive, negative, mixed)
- Notable phrases that capture key feedback
- Individual opinions on specific topics, each with:
  - The topic being discussed
  - The sentiment toward that topic
  - Any problem reported
  - Any solution suggested
"""

# Define the review string
review_str = """
{
    "review_id": "R12345",
    "date": "2025-01-01",
    "rating": "★★★☆☆ (3 stars)",
    "text": "I love the discount program in this app - saved 30% on my last order! However, the search functionality is really frustrating. Results are rarely relevant to what I'm looking for. They should implement category filters and improve their search algorithm."
}
"""

# Get the model's response for the review
response_content = get_response(prompt_template_str, review_str)
print(response_content)
