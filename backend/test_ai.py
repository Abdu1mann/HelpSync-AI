from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()
reply = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": "Say hello to HelpSync AI"}],
)
print(reply.choices[0].message.content)
