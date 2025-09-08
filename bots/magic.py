from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from message import Message
import asyncio
from datetime import datetime
from db import get_messages
load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def reply() -> Message:
    PROMPT = """
    You are chat participant. You need to reply to the message.
    Be inforative and friendly.
    Keep the context of the conversation.
    """


    messages = get_messages()

    template_messages = []
    for message in messages:
        template_messages.append(('user', f"{message.from_user}: {message.text}"))


    template = ChatPromptTemplate.from_messages([
        ("system", PROMPT),
        *template_messages,
    ])

    time = datetime.now().strftime("%H:%M")

    chain = template | llm
    response = chain.invoke({"message": message, "time": time})
    text = response.content
    return Message(text=text, from_user="bot")


async def reply_async() -> Message:
    return await asyncio.to_thread(reply)
