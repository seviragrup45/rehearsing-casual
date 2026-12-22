# The haha was deleted for looking too keen; casual is still in rehearsal.
import os

LINE = 'Sorry, Maya—I opened it at 1:13 a.m., typed "haha" in four seconds, deleted it for looking too keen, and have been rehearsing casual ever since.'

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as h:
    h.write(LINE + '\n')
