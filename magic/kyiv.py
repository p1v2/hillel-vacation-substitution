from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()



def get_excuse():
    PROMPT = "Create a poem about Kyiv."

    for i in range(0, 21):
        for _ in range(3):
            llm = ChatOpenAI(model="gpt-4o-mini", temperature=i/10)
            reply_content = llm.invoke(PROMPT).content
            
            print(f"Temperature: {i/10}, Reply: {reply_content}")
            print("--------------------------------")

            open("poem.txt", "a").write(f"Temperature: {i/10}\n{reply_content}\n\n")



if __name__ == "__main__":
    get_excuse()
