from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
load_dotenv()


class City(BaseModel):
    name: str
    weather_degrees_celsius: int

class StructuredOutput(BaseModel):
    cities: list[City]


llm = ChatOpenAI(model="gpt-4o-mini")

PROMPT = """
You are a weather assistant.
You need to generate list of 10 Ukrainian cities and their weather in degrees Celsius during the date {date}.
Be realistic.

The output should be in the following format:
{{
    "cities": [
        {{
            "name": "City name",
            "weather_degrees_celsius": "Weather in degrees Celsius"
        }}
    ]
}}

Reply only with the JSON, no other text.
"""


def get_cities_for_all_months() -> dict[int, StructuredOutput]:
    """Get cities for all 12 months of 2025"""
    results = {}
    parser = PydanticOutputParser(pydantic_object=StructuredOutput)
    chain = llm | parser
    
    for month in range(1, 13):
        date = f"2025-{month:02d}-01"
        response = chain.invoke(PROMPT.format(date=date))
        results[month] = response
    
    return results

if __name__ == "__main__":
    results = get_cities_for_all_months()

    for month, result in results.items():
        print(f"Month: {month}")
        print(result)
        print("--------------------------------")