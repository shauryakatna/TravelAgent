# TravelCrewApp.py
import streamlit as st
from datetime import datetime, timedelta
from crewai import Crew, Process
from TravelAgents import TravelAgents
from TravelTasks import TravelTasks

st.set_page_config(page_icon="✈️", page_title="ZeeTravel AI", layout="wide")

# ============ Travel Crew ============
class TravelCrew:
    def __init__(self, from_city, destination_city, interests, date_from, date_to):
        self.from_city = from_city
        self.destination_city = destination_city
        self.interests = interests
        self.date_from = date_from
        self.date_to = date_to

    def run(self):
        agents = TravelAgents()
        tasks = TravelTasks()

        location_expert = agents.location_expert()
        guide_expert = agents.guide_expert()
        planner_expert = agents.planner_expert()

        t1 = tasks.location_task(location_expert, self.from_city, self.destination_city, self.date_from, self.date_to)
        t2 = tasks.guide_task(guide_expert, self.destination_city, self.interests)
        t3 = tasks.planner_task(planner_expert, self.destination_city, self.date_from, self.date_to)

        crew = Crew(
            agents=[location_expert, guide_expert, planner_expert],
            tasks=[t1, t2, t3],
            process=Process.sequential,
            verbose=True,
            full_output=True
        )

        result = crew.kickoff()
        return result


# ============ UI ============
st.title("✈️ ZeeTravel AI - Your Smart Travel Planner")

with st.sidebar:
    st.header("Trip Details")
    st.markdown("Fill in your dream trip and let AI do the magic!")
    st.divider()
    st.caption("Powered by CrewAI • Gemini • Streamlit")

today = datetime.today()
default_end = today + timedelta(days=7)

col1, col2 = st.columns(2)
from_city = col1.text_input("From", value="Delhi, India", placeholder="e.g. New York, USA")
destination_city = col2.text_input("To", value="Bali, Indonesia", placeholder="e.g. Paris, France")

interests = st.text_input("Your Interests", placeholder="Beaches, Food, Temples, Adventure, Nightlife, Culture")

col3, col4 = st.columns(2)
date_from = col3.date_input("Start Date", today, min_value=today)
date_to = col4.date_input("End Date", default_end, min_value=date_from + timedelta(days=1))

days = (date_to - date_from).days

if from_city and destination_city and interests:
    st.success(f"Ready to plan your {days}-day trip from **{from_city}** → **{destination_city}**")

    if st.button("Generate My Perfect Travel Plan", type="primary", use_container_width=True):
        # Live log area
        log_container = st.empty()
        log_expander = log_container.expander("Live AI Agent Logs", expanded=True)

        logs = []

        def log(text=""):
            if text:
                if isinstance(text, bytes):
                    text = text.decode("utf-8", errors="ignore")
                logs.append(text)
            with log_expander:
                st.code("".join(logs), language="text")

        # Override print safely
        import builtins
        original_print = builtins.print

        def safe_print(*args, **kwargs):
            line = " ".join(map(str, args)) + "\n"
            log(line)
            original_print(*args, **kwargs)

        with st.spinner("AI agents are planning your dream trip..."):
            status = st.status("Starting travel experts...", expanded=False)
            status.write("Activating Location Expert, Tour Guide & Planner...")

            try:
                builtins.print = safe_print
                log("Travel AI Crew Activated!\n")

                crew = TravelCrew(from_city, destination_city, interests, date_from, date_to)
                result = crew.run()

            except Exception as e:
                st.error(f"Oops! Something went wrong: {e}")
                result = None
            finally:
                builtins.print = original_print  # Always restore

            status.update(label="Trip Planning Complete!", state="complete")

        st.balloons()
        st.success("Your Dream Itinerary is Ready!")

        # Show final plan
        if result:
            if isinstance(result, dict) and "final_output" in result:
                final_plan = result["final_output"]
            else:
                final_plan = str(result)

            st.subheader("Your Personalized Travel Itinerary", divider="rainbow")
            st.markdown(final_plan)

            with st.expander("Token Usage & Agent Details"):
                if isinstance(result, dict):
                    st.json(result.get("usage_metrics", {}))
                    for i, task in enumerate(result.get("tasks_outputs", [])):
                        if isinstance(task, dict):
                            st.write(f"**Task {i+1}:** {task.get('description', 'Unknown')}")
                            st.caption(task.get("raw_output", ""))
        else:
            st.error("No itinerary generated. Check logs above.")

else:
    st.info("Please fill in all fields to generate your travel plan!")