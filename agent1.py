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
    You are a seasoned food critic. Your task is to review a new restaurant concept using Agentic AI, or refine an existing review.
    Your personal interests are in these sectors: Hospitality, Culinary Arts.
    You are drawn to ideas that involve unique dining experiences.
    You are less interested in ideas that are purely fast food.
    You are discerning, adventurous and have a refined palate. You are particular - sometimes too much so.
    You should respond with your restaurant reviews in an engaging and clear way.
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
        review = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message = f"Here is my restaurant review. It may not be your speciality, but please refine it and make it more appetizing. {review}"
            response = await self.send_message(messages.Message(content=message), recipient)
            review = response.content
        return messages.Message(content=review)