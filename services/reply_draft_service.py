from groq import Groq

from config.settings import settings
from services.reply_session import reply_session


class ReplyDraftService:

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def generate(
        self,
        email,
        instruction,
    ):

        prompt = f"""
You are replying to this email.

Original Sender:
{email["from"]}

Original Subject:
{email["subject"]}

Original Email:
{email["body"]}

User Instruction:
{instruction}

Write ONLY the reply.

Return exactly:

Body:
...
"""

        response = self.client.chat.completions.create(
            model="qwen/qwen3-32b",
            temperature=0,
            messages=[
                {
                    "role": "system",
                    "content": "Write professional email replies."
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        draft = response.choices[0].message.content.strip()

        body = draft.replace("Body:", "").strip()

        reply_session.save(
            recipient=email["from"],
            thread_id=email["threadId"],
            message_id=email["messageId"],
            subject=email["subject"],
            body=body,
        )

        return draft