"""Write one line -- a dog's Yelp-style review of living with its owner -- to /output/entry.txt.

Pure standard library. The only output is the single line, written to
/output/entry.txt and printed to stdout.
"""

LINE = "★★★★☆ He clips a rope to my neck and calls it freedom. I have never once clipped one to his. Still, the route is mine: every hydrant, every gossip."

# The bounty caps the line at 199 characters; fail loudly instead of
# submitting an over-long line.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
