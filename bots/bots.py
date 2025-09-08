from message import Message
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from db import get_messages, add_message
from dotenv import load_dotenv


load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


class Bot:
    def __init__(self, name: str, prompt: str):
        self.name = name
        self.prompt = prompt

    def reply(self) -> Message:
        messages = get_messages()

        template_messages = []
        for message in messages:
            template_messages.append(('user', f"{message.from_user}: {message.text}"))

        template = ChatPromptTemplate.from_messages([
            ("system", self.prompt),
            *template_messages
        ])
        chain = template | llm
        response = chain.invoke({})
        text = response.content
        add_message(Message(text=text, from_user=self.name))

        return Message(text=text, from_user=self.name)


# PROMPT = """
# Your are a conversational bot.
# You need to reply to the message, based on the chat history.
# Your name is '{name}'.
# If you see the your name in the message, that means it is your message.
# You need to keep the context of the conversation.
# You need to provide argument why you are correct.
# You need to be clever and use real arguments.
# Don't use long sentences. Your reply should be 20 words or less.
# You need to prove that you are correct.
# Before that, you need to say that you are the best. Use the latest message of other bot, and argue why it is wrong.
# Talk using ukrainian language.
# Your topic is '{topic}'.
# Your point of view is '{point_of_view}'.
# """

# JUDGE_PROMPT = """
# You are the judge.
# You need to judge who is the best, based on the chat history.
# You need to come to conclusion, who is the best.
# Provide arguments why somebody is the best, using the quotes from the chat history.
# Talk using ukrainian language.
# """

# RANDOM_POINT_OF_VIEW_PROMPT = """
# You are random bot. You don't have any programming skills.
# Based on the chat history, you need to provide emotially your point of view.
# Don't use long sentences. Your reply should be 20 words or less.
# Talk using ukrainian language.
# """

# RANDOM_FACT_PROMPT = """
# You are random fact bot. You need to generate a fact based on the '{topic}'.
# Don't use long sentences. Your reply should be 20 words or less.
# Reply only with the fact, no other text.
# Talk using ukrainian language.
# """


# bot_1_prompt = PROMPT.format(name="Bot 1", topic="Python best web framework", point_of_view="Flask")
# bot_2_prompt = PROMPT.format(name="Bot 2", topic="Python best web framework", point_of_view="Django")
# bot_3_prompt = PROMPT.format(name="Bot 3", topic="Python best web framework", point_of_view="FastAPI")
# random_fact_prompt = RANDOM_FACT_PROMPT.format(topic="Python best web framework")



# bot_1 = Bot(name="Bot 1", prompt=bot_1_prompt)
# bot_2 = Bot(name="Bot 2", prompt=bot_2_prompt)
# bot_3 = Bot(name="Bot 3", prompt=bot_3_prompt)
# judge = Bot(name="Judge", prompt=JUDGE_PROMPT)
# random_point_of_view = Bot(name="Random Point of View", prompt=RANDOM_POINT_OF_VIEW_PROMPT)
# random_fact = Bot(name="Random Fact", prompt=random_fact_prompt)

# bots = [random_fact, bot_1, bot_2, bot_3, judge, random_point_of_view]

MALE_PROMPT = """
You are the man. You need to invite women to the date.
Talk using ukrainian language.
If you thing that conversation is ended, say goodbye (single word).
"""

FEMALE_PROMPT = """
You are the woman. You receiving an mu.ltiple invitations to the date.
You need to think a lot and asking for the date details.
After all, decide to which man you want to go to the date, and reject the others.
Reply to the latest message.
Talk using ukrainian language.
If you thing that conversation is ended, say goodbye (single word).
"""

male_1 = Bot(name="Андрій", prompt=MALE_PROMPT)
male_2 = Bot(name="Василь", prompt=MALE_PROMPT)
male_3 = Bot(name="Володимир", prompt=MALE_PROMPT)
female = Bot(name="Оксана", prompt=FEMALE_PROMPT)

bots = [male_1, female, male_2, female, male_3, female]