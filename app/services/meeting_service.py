from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

from app.config import settings
from app.schemas.meeting import MeetingSummary

# 1. Connect to Groq
llm = ChatGroq(
    model=settings.GROQ_MODEL,
    api_key=settings.GROQ_API_KEY,
    temperature=0,
)

# 2. Create the prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are an AI meeting assistant.

    Your tasks:
    - Summarize the meeting.
    - Identify key discussion points.
    - Extract decisions.
    - Identify action items.
    - Do not invent information.
    """),
    ("human", "Analyze this meeting transcript:\n{transcript}"),
])

# 3. Connect prompt and LLM, returning structured output
chain = prompt | llm.with_structured_output(MeetingSummary)


# 4. Summarize function
def summarize_meeting(transcript: str) -> MeetingSummary:
    return chain.invoke({"transcript": transcript})
