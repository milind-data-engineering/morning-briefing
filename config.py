import os
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
RESEND_API_KEY = os.getenv("RESEND_API_KEY")
TO_EMAIL = os.getenv("TO_EMAIL")

CHANNELS = [
    {"name": "Y Combinator", "id": "UCcefcZRL2oaA_uBNeo5UOWg"},
    {"name": "a16z", "id": "UC9cn0TuPq4dnbTY-CBsm8XA"},
    {"name": "My First Million", "id": "UCGy7SkBjcIAgTiwkXEtPnYg"},
    {"name": "All-In Podcast", "id": "UCESLZhusAkFfsNsApnjF_Cg"},
    {"name": "Lenny's Podcast", "id": "UC6t1O76G0jYXOAoYCm153dA"},
    {"name": "20VC", "id": "UCf0PBRjhf0rF8fWBIxTuoWA"},
    {"name": "Andrej Karpathy", "id": "UCPk8m_r6fkUSYmvgCBwq-sw"},
    {"name": "Aakash Gupta (Product Growth)", "id": "UCsHBhXybRz2CCfpU0hWp7ow"},
]

HOURS_LOOKBACK = 24