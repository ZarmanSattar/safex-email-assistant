"""
Sample run: demonstrates the AI Email Assistant on a few common customer
emails and prints the detected category + suggested reply for each.

Run:
    python sample_run.py

If a GROQ_API_KEY environment variable is set, replies are generated live
by the LLM. Otherwise, the module falls back to offline template replies
so this script always produces output.
"""

from email_assistant import draft_reply

SAMPLE_EMAILS = [
    "Hi, I was charged twice on my last invoice, can you please check this?",
    "I want a refund for my last order, the product arrived damaged.",
    "The app keeps crashing every time I try to log in, please help.",
    "This is the second time my order has been delayed, I'm really unhappy with this service.",
    "Hi, what are your customer support hours and how do I contact you?",
]

if __name__ == "__main__":
    for i, email in enumerate(SAMPLE_EMAILS, start=1):
        result = draft_reply(email)
        print(f"--- Sample {i} ---")
        print(f"Customer email : {email}")
        print(f"Detected category : {result['category']}")
        print(f"Mode : {result['mode']}")
        print(f"Suggested reply :\n{result['reply']}")
        print()
