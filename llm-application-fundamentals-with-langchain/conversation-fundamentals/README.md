# Multi-Turn Conversations

- Multi-turn conversations maintain an ongoing dialogue through a list of messages exchanged between user and model, ideal for interactions that naturally unfold across multiple exchanges
- In contrast to single-turn conversations (one input, one output), multi-turn interactions allow clarification of details, refinement of requests, and building upon previously shared information
- Conversation structure consists of three message types:
  - **System Message** (instructions to the model)
  - **Human Message** (user input)
  - **AI Message** (model's response)

# System Message

- The system message tells the model what kind of assistant it should be
- A basic system message describes the assistant's role and what it should help users with
- The more specific the system message, the more consistently the model behaves across conversations

# Chatbot Implementation

```python
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

DEFAULT_MODEL = "gpt-6-luna"


SYSTEM_MESSAGE = """
You are a helpful assistant.
"""


class ChatBot:
    def __init__(self):
        """Initialize the Chatbot."""
        self.model = init_chat_model(model=DEFAULT_MODEL, temperature=0, reasoning_effort="none")
        self.system_msg = SystemMessage(content=SYSTEM_MESSAGE)
        self.messages = [self.system_msg]

    def get_response(self, user_message: str) -> str:
        """Process user message and get AI response."""
        # Receive the user's message and append it to the conversation
        self.messages.append(HumanMessage(content=user_message))

        # Send the conversation to the model
        response = self.model.invoke(self.messages)

        # Return the conversation to the user
        self.messages.append(AIMessage(content=response.text))

        return response.text
```

- Implementation follows seven steps:
  1. Craft system message
  2. Initialize conversation
  3. Receive user message
  4. Send to model
  5. Get response
  6. Append response
  7. Return updated conversation
- **Chatbot Logic** class encapsulates model initialization, system message setup, and conversation management
- **Chatbot UI** class handles user interaction through Gradio components, manages message display, and connects UI events to chatbot functions

# Conversation Persistence

```python
import datetime
import sqlite3
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, BaseMessage
from langchain_community.chat_message_histories import SQLChatMessageHistory
from dotenv import load_dotenv
from typing import List, Optional

load_dotenv()

DEFAULT_MODEL = "gpt-6-luna"
DB_CONNECTION_STRING = "sqlite:///conversations.db"


SYSTEM_MESSAGE = """
You are a helpful assistant.
"""


class ChatBot:
    def __init__(self, session_id: Optional[str] = None):
        """Initialize the Chatbot."""
        self.model = init_chat_model(model=DEFAULT_MODEL, temperature=0, reasoning_effort="none")
        self.system_msg = SystemMessage(content=SYSTEM_MESSAGE)

        self._initialize_session(session_id)
        self._initialize_history()

    def _initialize_session(self, session_id: Optional[str] = None) -> None:
        self.session_id = self._generate_session_id() if not session_id else session_id

    def _generate_session_id(self) -> str:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"Chat - {timestamp}"

    def _initialize_history(self) -> None:
        """Initialize or load the conversation for the current session."""
        self.history = SQLChatMessageHistory(
            session_id=self.session_id, connection_string=DB_CONNECTION_STRING
        )
        if not self.history.get_messages():
            self.history.add_message(self.system_msg)

    def get_response(self, user_message: str) -> str:
        """Process user message and get AI response."""
        if not (user_message := user_message.strip()):
            return ""

        # Add a user message to the history
        self.history.add_message(HumanMessage(content=user_message))

        # Get response
        response = self.model.invoke(self.history.get_messages())

        # Add AI response to history
        self.history.add_message(AIMessage(content=response.text))

        return response.text

    def new_session(self) -> None:
        """Create a new conversation."""
        self._initialize_session()
        self._initialize_history()

    def load_session(self, session_id: str) -> None:
        """Load an existing conversation."""
        if not session_id:
            return

        self._initialize_session(session_id)
        self._initialize_history()

    def get_messages(self) -> List[BaseMessage]:
        """Get all messages from the current session."""
        return self.history.get_messages()

    @staticmethod
    def get_previous_conversations() -> List[str]:
        """Get a list of all available conversations."""
        # SQL Query to get previous conversations with more than just the system message
        query = """
        SELECT session_id FROM message_store
        GROUP BY session_id
        HAVING COUNT(*) > 1
        ORDER BY session_id DESC
        """

        # Get the database path from the connection string
        db_path = DB_CONNECTION_STRING.replace("sqlite:///", "")
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
        cursor.execute(query)
        return [row[0] for row in cursor.fetchall()]
```

- **Persistence** enables loading conversations in future sessions using a database (`SQLChatMessageHistory`)
- **Session management** requires unique session IDs to link conversations to specific users
- **Database operations** handle initialization, message storage/retrieval, and querying previous conversations
- **UI integration** provides controls for creating new sessions and loading existing conversations
