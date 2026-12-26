
from typing import Dict
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

# Initialize the language model
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# Define the classification prompt
classification_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an academic research classification agent.

        Classify the given research text into ONE of these categories:
        - Artificial Intelligence
        - Data Science
        - Cybersecurity
        - Robotics
        - Natural Language Processing
        - Computer Vision
        - Other

        Return ONLY valid JSON with:
        category: the selected category
        confidence: a number between 0 and 1
        explanation: a short explanation
        """
    ),
    ("human", "Research text: {text}")
])

# Build the LangChain chain
classification_chain = (
    classification_prompt
    | llm
    | JsonOutputParser()
)


def classification_agent(text: str) -> Dict:
    """
    Classify an academic research text.

    Input:
        text (str): Research abstract or document text.

    Output:
        Dict: category, confidence, and explanation.
    """

    if not text or not text.strip():
        raise ValueError("Research text cannot be empty.")

    result = classification_chain.invoke({"text": text})

    return {
        "category": result["category"],
        "confidence": float(result["confidence"]),
        "explanation": result["explanation"]
    }
