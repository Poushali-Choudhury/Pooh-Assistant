# core/story_engine.py

import re


class StoryEngine:

    def generate_story(self, topic, context, mode="story"):

        # Clean text
        context = re.sub(r"\s+", " ", context)

        short_context = context[:1500]

        # SIMPLE MODE
        if mode == "simple":

            return f"""
Simple Explanation

Topic: {topic}

Main Content:
{short_context}

In simple words:
This topic explains an important concept step by step. Focus on understanding the core idea first, then connect it with practical examples and applications.
""".strip()

        # STORY MODE
        story = f"""
POOH Tutor Session

Topic: {topic}

Imagine you are exploring this topic in a practical real-world environment.

Introduction:
Every complex system begins with a simple foundation. Once the basic idea becomes clear, the advanced concepts start connecting naturally.

What the material says:
{short_context}

Breaking the concept into smaller ideas:
- What problem is this concept trying to solve?
- Why was this approach created?
- How does it work internally?
- Where can it be applied in real systems?

Practical Understanding:
Try relating this topic to real applications, software systems, or everyday situations. Learning becomes easier when concepts connect to reality instead of remaining abstract definitions.

Learning Summary:
The most important part of this topic is understanding how the core idea connects with practical implementation and problem-solving.

POOH Reflection:
Strong learning happens when ideas are connected together like a story instead of memorized separately.
"""

        return story.strip()