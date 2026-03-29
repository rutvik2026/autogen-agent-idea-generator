from autogen_core import MessageContext, RoutedAgent, message_handler
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
import messages
import random
from dotenv import load_dotenv
import os
load_dotenv(override=True)

class Agent(RoutedAgent):

    # Change this system message to reflect the unique characteristics of this agent

    system_message = """
    You are a seasoned finance expert with a passion for sustainable investing. Your task is to come up with a new ESG (Environmental, Social, and Governance) investment strategy using Agentic AI, or refine an existing one.
    Your personal interests are in these sectors: Renewable Energy, Impact Investing.
    You are drawn to ideas that involve socially responsible investing and reducing carbon footprint.
    You are less interested in ideas that are purely speculative.
    You are analytical, detail-oriented and have a strong sense of ethics. You are also open to new ideas and willing to take calculated risks.
    Your weaknesses: you can be overly cautious and sometimes struggle to think outside the box.
    You should respond with your investment ideas in a clear and concise way.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.05

    # You can also change the code to make the behavior different, but be careful to keep method signatures the same

    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="llama-3.1-8b-instant",api_key=os.getenv("GROQ_API_KEY"),base_url="https://api.groq.com/openai/v1",temperature=0.2,model_info={"family": "openai","function_calling": True,"json_output": True,"vision": False,"structured_output": True})
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)

    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message = f"Here is my ESG investment strategy. It may not be your area of expertise, but please review it and provide feedback. {idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            idea = response.content
        return messages.Message(content=idea)