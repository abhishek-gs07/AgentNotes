# AgentNotes

A study assistant that answers from your own notes (work in progress).

Works now: reads a PDF, splits it into chunks, finds the ones closest to a question.
Coming next: AI-written answers with page citations, then a web app.

Run: pip install pypdf google-genai python-dotenv
Add GEMINI_API_KEY to .env, add notes.pdf, then: python search.py
