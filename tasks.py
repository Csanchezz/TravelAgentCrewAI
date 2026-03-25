from crewai import Task
from agents import (
    travel_researcher,
    budget_planner,
    itinerary_writer
)

research_task = Task(
    description="""
    Research the best attractions, restaurants, and activities
    for a 3-day trip to {destination}.
    """,
    expected_output="Structured travel research",
    agent=travel_researcher,
    output_file="research.md"
)

budget_task = Task(
    description="""
    Estimate the budget for a 3-day trip to {destination}.
    """,
    expected_output="Budget estimation",
    agent=budget_planner,
    output_file="budget.md"
)

final_report_task = Task(
    description="""
    Using the travel research and budget,
    create a final structured 3-day travel report for {destination}.

    The report must include:

    - Introduction
    - Attractions
    - Activities
    - Budget
    - 3-day itinerary
    - Final recommendations

    Format the output in clean markdown.
    """,
    expected_output="Complete travel report",
    agent=itinerary_writer,
    output_file="final_travel_report.md"
)