from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()

PROMPT = """
You are a coding assistant.

You receive a file with the code.
<code>
{code}
</code>

You need to write an update file content with the code, according to user requirements.
Write a new file content with the code.
Don't use any explanations, just write code.

If you really want to explain anything, use code comments.
"""

llm = ChatOpenAI(model="gpt-5")

def assistant(code, user_requirements):
    template = ChatPromptTemplate.from_messages([
        ("system", PROMPT),
        ("user", "{user_requirements}")
    ])
    
    # Create a chain and invoke with variables
    chain = template | llm
    response = chain.invoke({
        "code": code,
        "user_requirements": user_requirements
    })
    return response.content

if __name__ == "__main__":
    try:
        with open("app.py", "r") as f:
            code = f.read()
    except FileNotFoundError:
        code = ""  # or provide default code
    
    user_requirements = "Rename 'Simple Flask App' to 'Hillel Flask App'"
    new_code = assistant(code, user_requirements)

    open("app.py", "w").write(new_code)
