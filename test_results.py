import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.template.loader import render_to_string
from polls.models import Question

q = Question.objects.get(id=3)
html = render_to_string('polls/results.html', {'question': q})
print('RENDERED:', len(html), 'bytes')
print('CONTENT:')
print(html)
