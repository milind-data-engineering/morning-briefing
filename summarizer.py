import anthropic
from config import ANTHROPIC_API_KEY

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def summarize_video(video):
    prompt = f"""You are a sharp, concise analyst creating a morning briefing for a busy professional.

Video: "{video['title']}"
Channel: {video['channel']}

Transcript:
{video['transcript']}

Write a briefing entry with exactly these sections:

**What was discussed** (2-3 sentences, plain English)
**Why it matters** (1-2 sentences, real-world impact)
**Key takeaway** (one punchy sentence)

Be direct. No fluff. Write like you're texting a smart friend."""

    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text

def run_eval(summary, video_title):
    """Simple LLM-as-judge eval — scores the summary quality"""
    eval_prompt = f"""Rate this AI-generated video summary on three criteria.

Video: "{video_title}"
Summary: {summary}

Score each from 1-5:
1. Clarity (is it easy to understand?)
2. Relevance (does it capture what actually matters?)
3. Conciseness (is it tight, no fluff?)

You MUST respond in this exact format with nothing else:
CLARITY: X
RELEVANCE: X
CONCISENESS: X
VERDICT: pass or fail"""

    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=100,
        messages=[{"role": "user", "content": eval_prompt}]
    )
    result = message.content[0].text.strip().lower()
    print(f"  Eval result: {result}")
    passed = "verdict: pass" in result
    return {"scores": result, "passed": passed}

def summarize_all(videos):
    summaries = []
    for video in videos:
        print(f"Summarizing: {video['title']}")
        summary = summarize_video(video)
        eval_result = run_eval(summary, video['title'])
        
        if eval_result["passed"]:
            summaries.append({
                "title": video["title"],
                "channel": video["channel"],
                "url": video["url"],
                "published": video["published"],
                "summary": summary,
                "eval": eval_result["scores"]
            })
            print(f"  ✓ Passed eval")
        else:
            print(f"  ✗ Failed eval — skipping")
    return summaries