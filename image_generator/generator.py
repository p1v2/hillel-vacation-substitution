from openai import OpenAI
from dotenv import load_dotenv
import base64
import requests
load_dotenv()

client = OpenAI()

def generate_image(prompt):
    response = client.images.generate(
        model="dall-e-3",
        prompt=prompt,
        size="1024x1024"
    )
    
    print(response.data[0])

    url = response.data[0].url

    image_bytes = requests.get(url).content

    with open(f"{prompt}.png", "wb") as f:
        f.write(image_bytes)
    
    print(f"Image saved to {prompt}.png")

if __name__ == "__main__":
    prompt = "Python Pro teacher during the lesson"
    print(generate_image(prompt))
