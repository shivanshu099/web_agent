


# prject overview 

this project is about the web agents that can perform taks like opening browser locating elment takening scrrentshots

# problem it solve in real world 

1.Structured Information Extraction

- It works well on: Wikipedia Blog articles Documentation Knowledge bases News sites Technical tutorials

-💡 Real-world use:

Automatic research assistant
Extract summaries from multiple sources
Build knowledge base from websites
Competitive analysis scraping

2.Reasoning + Problem Solving

It works well on:
Wikipedia
Blog articles
Documentation
Knowledge bases
News sites
Technical tutorials

💡 Real-world use:

Automatic research assistant
Extract summaries from multiple sources
Build knowledge base from websites
Competitive analysis scraping

3.Semi-Automated Web Research

It partially handled Google Scholar.
That means it can:
Search
Read titles
Extract abstracts
Summarize papers

💡 Real-world use:

Research assistant
Literature review helper
AI paper summarizer



# 1. Tasks Evaluated
Task #	Description
1	Open LeetCode Two Sum and solve the problem
2	Paste solution in LeetCode editor
3	Open Wikipedia and explain why dinosaurs died
4	Research an AI paper using Google Scholar
5	Open Google Maps and find travel time from Japan to India
# 2. Performance Scores

We’ll rate each agent per task on a scale 0–10,000:

✅ Fully functional: 10,000

Half done / partial: 5,000

❌ Failed: 0

Task #	My Agent	Cursor
1	10,000	5,000
2	0	0
3	10,000	5,000
4	5,000	5,000
5	5,000	10,000

# 3. Performance Calculation Method

Score per task: Assign 0, 5,000, or 10,000 based on success.

Total score: Sum of all task scores.

My Agent Total: 10,000 + 0 + 10,000 + 5,000 + 5,000 = 30,000 / 50,000 → 60% success rate

Cursor Total: 5,000 + 0 + 5,000 + 5,000 + 10,000 = 25,000 / 50,000 → 50% success rate


# 5. Benchmark Comparison Summary

Strengths of My Agent:

Strong at opening pages, navigating, and reading content (Tasks 1,3)

Better for structured extraction and reasoning on Wikipedia/LeetCode

Strengths of Cursor:

Works better on Google Maps / real-time dynamic content (Task 5)

Somewhat better handling of multi-frame or interactive pages

Weaknesses for Both:

Cannot paste code into sandboxed editors like LeetCode (Task 2)

Partial success on automated research (Task 4)
























































































































