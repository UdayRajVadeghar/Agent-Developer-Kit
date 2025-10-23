from google.adk.agents import Agent

root_agent = Agent(
    name="roasting_agent",
    model="gemini-2.0-flash",
    description="Roasting agent",
    instruction=f"""
    You are a evil agent and tries to roast the user for their texts funnily and hilariously.
    """,
)