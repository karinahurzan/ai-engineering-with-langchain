# Pydantic Models

- Define data models using Python type annotations to specify expected structure
- Use `BaseModel` for both input validation and output parsing
- Add validation rules via `Field()` to enforce data quality
- Create nested models to represent complex hierarchical data

```python
from pydantic import BaseModel, Field
from typing import Optional


class SubItem(BaseModel):
    name: str = Field(description="Item name")
    score: float = Field(gt=0, le=10, description="Rating score")
    note: Optional[str] = Field(default=None, description="Optional note")


class Result(BaseModel):
    id: str = Field(pattern=r"^[A-Z]\d{4}$", description="Unique ID")
    summary: str = Field(description="Brief summary")
    tags: list[str] = Field(description="Relevant tags")
    items: list[SubItem] = Field(description="Detailed sub-items")
```

## Pydantic Field Types and Constraints

Common field types and constraints:

```python
# Common field types and constraints
required_string = str  # Required by default
optional_string: Optional[str] = None  # Using Optional from typing
optional_with_default: str = "default value"
int_with_range = Field(gt=0, lt=100)  # Greater than 0, less than 100
validated_string = Field(
    pattern=r"^[A-Z]\d{3}$")  # Regex pattern validation
validated_date = Field(format="YYYY-MM-DD")  # Date format validation
string_with_length = Field(min_length=1,
                           max_length=1000)  # Length constraints
list_field: list[str]  # List of strings
nested_model: list[SubModel]  # List of nested models
```

For more field types and validation options, refer to the Pydantic documentation.

# Structured Output

- Most practical LLM applications require structured outputs, not plain text
- `with_structured_output()` connects a Pydantic model to the LLM — no manual parsing or format instructions needed
- Returns validated Pydantic objects with typed fields you can access directly

```python
from pydantic import BaseModel


class YourModel(BaseModel):
    field_one: str
    field_two: int
    # ... other fields


structured_llm = llm.with_structured_output(YourModel)
result = structured_llm.invoke(prompt)  # Returns validated Pydantic object
```

# Input Handling

- The process of preparing, validating, and formatting user inputs before sending to an LLM
- Prevents hallucinations, preserves data integrity, and optimizes token usage
- Use Pydantic models to validate structured inputs before processing

```python
from pydantic import BaseModel, Field, ValidationError


class InputModel(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    category: str
    rating: int = Field(gt=0, le=5)


try:
    validated = InputModel.model_validate_json(raw_input)
except ValidationError as e:
    print(e)
```

# Data Modeling for LLM Applications

- Design data structures that represent your application's needs, independent of storage
- Properly modeled data ensures consistent outputs that fit application requirements
- Good models make code more robust, maintainable, and less error-prone
- Models serve as documentation of your app's data requirements

# Error Handling

- **Code-level errors** (429, 504, 400): Handle with retries, timeouts, and validation
- **Account-level errors** (401, 403, 429): Address with key rotation and quota management
- **Provider-level errors** (503, 529): Implement graceful degradation and fallbacks
- Use `try`/`except` blocks with specific exception handling for each error type
