#!/usr/bin/env python3
"""Local architecture interview. Standard library only."""
import json
from datetime import datetime, timezone
from pathlib import Path

QUESTIONS = [
    'Who is the primary user and what outcome matters?',
    'What is the measurable success criterion?',
    'What is in scope and out of scope?',
    'What data is involved and who can access it?',
    'What are the latency, reliability and cost requirements?',
    'What alternatives were considered and why?',
    'How will failures be detected and handled?',
    'What evidence will prove the design works?',
]

def run(input_fn=input, output_fn=print):
    answers = []
    for number, question in enumerate(QUESTIONS, 1):
        output_fn(f'\n{number}/{len(QUESTIONS)}: {question}')
        answers.append({'question': question, 'answer': input_fn('> ').strip()})
    return {'created_at': datetime.now(timezone.utc).isoformat(), 'answers': answers}

def main():
    result = run()
    path = Path('architecture-interview.json')
    path.write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(f'\nSaved {path}')

if __name__ == '__main__':
    main()
