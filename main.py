from crew import travel_crew

def run():
    print("\n🌍 CrewAI Travel Planner Starting...\n")

    destination = input("Enter destination: ")

    result = travel_crew.kickoff(
        inputs={
            "destination": destination
        }
    )

    print("\n✅ Final Travel Report Generated\n")
    print(result)

    print("\n📄 File saved as: final_travel_report.md\n")


if __name__ == "__main__":
    run()