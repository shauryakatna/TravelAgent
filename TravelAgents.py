# TravelAgents.py – MISTRAL FREE VERSION (No Downloads, No Limits, Perfect)
import streamlit as st
from crewai import Agent, LLM
from TravelTools import SearchTool
import time

def auto_retry(max_retries=2):
    def decorator(fn):
        def wrapper(*args, **kwargs):
            for i in range(max_retries):
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    if i == max_retries - 1:
                        raise e
                    time.sleep(3 ** i)
        return wrapper
    return decorator

class TravelAgents:
    # MISTRAL: Free tier, fast, no rate limits for travel apps
    llm = LLM(
        model="mistral/mistral-small-latest",  # ← 1-LINE MAGIC: Free, handles long prompts
        api_key=st.secrets["MISTRAL_API_KEY"],
        temperature=0.7,
        max_tokens=1200
    )

    @auto_retry()
    def _agent(self, role, goal, backstory):
        return Agent(
            role=role,
            goal=goal,
            backstory=backstory,
            tools=[SearchTool.search_web],
            llm=self.llm,
            verbose=True,
            allow_delegation=False,
            max_iter=3
        )

    def location_expert(self):
        return self._agent(
            "Travel Logistics Expert",
            "Find best flights, hotels, and budget estimates",
            "You specialize in affordable travel deals and logistics."
        )

    def guide_expert(self):
        return self._agent(
            "Local Destination Expert",
            "Recommend top attractions based on user interests",
            "You know hidden gems and must-see spots everywhere."
        )

    def planner_expert(self):
        return self._agent(
            "Master Itinerary Planner",
            "Create realistic day-by-day travel plans",
            "You build fun, balanced itineraries that travelers love."
        )