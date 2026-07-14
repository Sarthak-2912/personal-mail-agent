from groq import Groq

from config.settings import settings
from services.draft_session import draft_session


class DraftService:

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def generate(
        self,
        recipient_name: str,
        recipient_email: str,
        instruction: str,
    ):

        prompt = f"""
You are an enterprise email assistant.

Recipient Name:
{recipient_name}

Recipient Email:
{recipient_email}

User Request:
{instruction}

Rules:
- Never invent information.
- Never change the user's intent.
- Do not mention meetings unless requested.
- Write ONLY the requested email.

Return EXACTLY in this format:

Subject: <subject>

Body:
<body>
"""

        response = self.client.chat.completions.create(
            model="qwen/qwen3-32b",
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": "You are an enterprise email assistant."
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        draft = response.choices[0].message.content.strip()

        print("\n========== RAW DRAFT ==========")
        print(draft)
        print("================================\n")

        subject = ""
        body = ""

        if "Subject:" in draft:

            after_subject = draft.split("Subject:", 1)[1]

            if "Body:" in after_subject:

                subject, body = after_subject.split("Body:", 1)

                subject = subject.strip()
                body = body.strip()

        draft_session.save(
            recipient=recipient_email,
            subject=subject,
            body=body,
        )

        return draft