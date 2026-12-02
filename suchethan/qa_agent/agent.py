from google.adk.agents import Agent

root_agent = Agent(
    name="qa_agent",
    model="gemini-2.5-flash",
    description="A helpful assistant that answers user questions.",
    instruction=(
        "You are a helpful assistant. Answer the user's questions clearly, "
        "accurately, and concisely. If you don't know the answer, say so."
    ),
)
