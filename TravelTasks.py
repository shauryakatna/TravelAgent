# TravelTasks.py
from crewai import Task

class TravelTasks:
    def location_task(self, agent, from_city, to_city, date_from, date_to):
        return Task(
            description=f"""
            Research travel from {from_city} to {to_city} ({date_from} to {date_to}).
            Find:
            - 3 good hotels (budget, mid, luxury)
            - Flight or train options
            - Estimated total budget in USD
            """,
            expected_output="List of hotels, transport options, and total budget.",
            agent=agent,
            output_file="01_logistics.md"
        )

    def guide_task(self, agent, to_city, interests):
        return Task(
            description=f"Find 5-7 top attractions in {to_city} that match these interests: {interests}. "
                        "Include short description and why it’s best for what.",
            expected_output="Bullet list of attractions with notes.",
            agent=agent,
            output_file="02_attractions.md"
        )

    def planner_task(self, agent, to_city, date_from, date_to):
        return Task(
            description=f"Create a complete day-by-day itinerary from {date_from} to {date_to} in {to_city}. "
                        "Use info from previous tasks. Make it realistic and fun!",
            expected_output="Day 1: Morning - Afternoon - Evening format.",
            agent=agent,
            output_file="03_final_itinerary.md"
        )