from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
import gradio as gr
from dotenv import load_dotenv

load_dotenv()


# Model: gpt-6-luna | Provider: openai

prompt_template_str = """
Your task is to advise a usefull book on a {topic} to me in a way that is:

1. Clear and intuitive
2. Concise (in under 100 words)
3. Tailored to me and what I already know

Use the following information to personalize your explanation:

- Background: Fullstack engineer working with Python and TypeScript
- Professional interests: Building production-ready AI chat applications
- Learning interests: AI concepts and terminal commands

Keep the personalization subtle and natural. Avoid references to my
background or interests unless they genuinely improve understanding.
"""

prompt_template = PromptTemplate.from_template(prompt_template_str)
model = init_chat_model("gpt-6-luna", model_provider="openai")


def generate_response(input_text: str):
    prompt = prompt_template.format(topic=input_text)
    result = model.invoke(prompt)
    return result.text


demo = gr.Interface(
    fn=generate_response,
    inputs=[gr.Textbox(label="Input Text", lines=1)],
    outputs=[gr.Textbox(label="Output Text", lines=1)],
    flagging_mode="never",
    title="LLM App",
    description="Send an topic about which you want to read a book",
)

demo.launch()
