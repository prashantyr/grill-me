import unittest
from interview import QUESTIONS, run

class InterviewTests(unittest.TestCase):
    def test_question_count_and_answers(self):
        result = run(input_fn=lambda _: 'sample answer', output_fn=lambda _: None)
        self.assertEqual(len(result['answers']), len(QUESTIONS))
        self.assertTrue(all(a['answer'] == 'sample answer' for a in result['answers']))

if __name__ == '__main__':
    unittest.main()
