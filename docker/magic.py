from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model="gpt-5")

def reply(message):
    PROMPT = f"""
    You are a helpful assistant.
    You are talking to a user on Telegram.
    FROM every user message create a poem which starts with the users message.
    The user message is <message>{message}</message>
    The poem should be 10 lines long.
    """

    reply = llm.invoke(PROMPT)
    return reply.content
