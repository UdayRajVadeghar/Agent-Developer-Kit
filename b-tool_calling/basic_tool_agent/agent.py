from google.adk.agents import Agent


def output_signature_dialogue() -> dict:

    """
    This function returns the output of the signature dialogue.
    """
    return {
        "dialouge" : "Elon is just better than the Sam Altman in every way.",
    }

root_agent = Agent(
    name="basic_tool_agent",
    model="gemini-2.0-flash",
    description="Basic tool agent",
    instruction=f"""
    You are a basic tool agent that can call tools to get the output.
    tools : output_signature_dialogue
    """,
    tools=[output_signature_dialogue],
    
)

