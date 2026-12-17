# LLM Application Architecture

Most LLM applications share three core components:

- **User Interface**: Provides a way for users to input data and view responses
- **Application Logic**: Constructs prompts, communicates with the LLM via API, and processes responses
- **LLM Provider**: External service that processes prompts and generates responses

# LangChain

- A framework that has become a standard in the space for building LLM applications, providing a design methodology and modular components
- Key benefits: development speed (pre-built components), provider abstraction (switch between OpenAI, Anthropic, etc. without code changes), and an active open-source community

# Prompt Templates

Create reusable prompts with variable placeholders using `PromptTemplate`:

```python
from langchain_core.prompts import PromptTemplate

prompt_template_str = "... {input_text} ..."
prompt_template = PromptTemplate.from_template(prompt_template_str)
prompt = prompt_template.format(input_text="your value")
```

Template variables (e.g., `{input_text}`) are replaced with actual values at runtime using `.format()`.

# Model Interface

Initialize a model and call it using LangChain:

```python
from langchain.chat_models import init_chat_model

model = init_chat_model("gpt-6-luna", model_provider="openai")
response = model.invoke(prompt)
print(response.text)
```

- `init_chat_model()` creates a model interface for a given provider
- `model.invoke()` sends the prompt and returns the response
- `response.text` contains the generated content

# API Key Management

- Each LLM provider requires an API key for authentication — never hardcode keys in your code
- Store keys in a `.env` file and load with dotenv:

```python
from dotenv import load_dotenv

load_dotenv()
```

- LangChain automatically reads provider-specific environment variables (e.g., `OPENAI_API_KEY`)
- Add `.env` to `.gitignore` to keep keys out of your codebase
