from crewai import Agent, LLM
import os
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model=os.getenv("OPENAI_MODEL_NAME"),
    temperature=float(os.getenv("OPENAI_TEMPERATURE"))
)

travel_researcher = Agent(
    role="Travel Researcher",
    goal="Find the best attractions, restaurants, and activities for a destination",
    backstory="""
    You are an experienced travel researcher who knows how to find
    interesting attractions, food, and cultural activities.
    You always provide clear and structured information.
    """,
    llm=llm,
    verbose=True
)

budget_planner = Agent(
    role="Budget Planner",
    goal="Estimate realistic travel costs",
    backstory="""
    You are a financial travel planner who estimates transportation,
    food, and activity costs for short trips.
    """,
    llm=llm,
    verbose=True
)

itinerary_writer = Agent(
    role="Itinerary Writer",
    goal="Create a simple and clear 3-day itinerary",
    backstory="""
    You are a professional travel guide who organizes travel plans
    into easy-to-follow daily schedules.
    """,
    llm=llm,
    verbose=True
)