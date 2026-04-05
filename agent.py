"""
Google ADK - Programmatic Execution
Math Tutor Agent
"""

import asyncio
import os
from google.adk.agents.llm_agent import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part


# ── Config ────────────────────────────────────────────────────────────────────
APP_NAME   = "math_tutor_app"
USER_ID    = "student_1"
SESSION_ID = "session_001"

# Set your Gemini API key here OR export GOOGLE_API_KEY=... in your terminal
os.environ["GOOGLE_API_KEY"] = ""
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "FALSE"


# ── Agent definition ──────────────────────────────────────────────────────────
agent = Agent(
    model="gemini-2.5-flash",
    name="math_tutor",
    instruction="""You are a patient and encouraging math tutor.
    Guide students through problems step-by-step using the Socratic method.
    Don't just give answers — ask guiding questions to help them discover solutions.
    Keep explanations concise and clear.""",
)


# ── Session + Runner setup ────────────────────────────────────────────────────
session_service = InMemorySessionService()

runner = Runner(
    agent=agent,
    app_name=APP_NAME,
    session_service=session_service,
)


# ── Core async runner ─────────────────────────────────────────────────────────
async def ask(question: str) -> str:
    """Send a single question to the agent and return the response text."""
    user_message = Content(
        role="user",
        parts=[Part(text=question)],
    )

    response_text = ""
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=user_message,
    ):
        if event.is_final_response() and event.content and event.content.parts:
            response_text = event.content.parts[0].text
            break

    return response_text


async def main():
    # Create session once
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )
    print(f"Session created: {SESSION_ID}\n")
    print("=" * 55)
    print("  Math Tutor Agent  |  type 'exit' to quit")
    print("=" * 55)

    # ── Demo: run a few preset questions ─────────────────────────────────────
    demo_questions = [
        "How do I solve 2x + 5 = 13?",
        "Subtract 5 from both sides?",
        "So x equals 4?",
    ]

    for q in demo_questions:
        print(f"\nYou   : {q}")
        answer = await ask(q)
        print(f"Agent : {answer}")

    # ── Interactive REPL ──────────────────────────────────────────────────────
    print("\n" + "─" * 55)
    print("Demo done. Now entering interactive mode...\n")

    while True:
        try:
            user_input = input("You   : ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if user_input.lower() in ("exit", "quit", "q"):
            print("Bye!")
            break
        if not user_input:
            continue

        answer = await ask(user_input)
        print(f"Agent : {answer}\n")


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    asyncio.run(main())
