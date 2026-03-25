from crewai import Crew, Process

from agents import (
    travel_researcher,
    budget_planner,
    itinerary_writer
)

from tasks import (
    research_task,
    budget_task,
    final_report_task
)

travel_crew = Crew(
    agents=[
        travel_researcher,
        budget_planner,
        itinerary_writer
    ],
    tasks=[
        research_task,
        budget_task,
        final_report_task
    ],
    process=Process.sequential,
    verbose=True
)