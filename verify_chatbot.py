import os
import sys
import unittest

os.chdir(r'C:\Users\DHONI\Desktop\FAQs Chatbot')
sys.path.insert(0, os.getcwd())

suite = unittest.defaultTestLoader.discover('tests')
result = unittest.TextTestRunner(verbosity=2).run(suite)
if not result.wasSuccessful():
    raise SystemExit(1)

from chatbot import FAQChatbot
bot = FAQChatbot()
response = bot.query('How can I start learning AI and machine learning?')
print('--- SAMPLE RESPONSE ---')
print(response['status'])
print(response['confidence'])
print(response['answer'])
