#!/bin/bash
# run.sh — makes a one-page AI news briefing.
#   Step 1: collect the 10 latest articles into news.json
#   Step 2: ask Claude to pick the 5 most important and write briefing.md
#
# How to run (in Terminal):
#   cd "/Users/bibinpv/Desktop/Claude AI/Project/ai-course/ai-project/briefing"
#   bash run.sh

set -e                       # stop straight away if any step fails
cd "$(dirname "$0")"         # work inside the briefing folder

echo "===== Briefing run started: $(date) ====="
echo "Step 1: collecting the latest news..."
python3 news_briefing.py

if ! command -v claude >/dev/null 2>&1; then
  echo
  echo "Can't find the 'claude' command. Install Claude Code first, then run this again:"
  echo "  npm install -g @anthropic-ai/claude-code"
  exit 1
fi

echo
echo "Step 2: asking Claude to write the briefing (this can take a minute)..."

PROMPT="The input is a JSON list of recent AI news articles (title, link, source, published date).
Pick the 5 most important stories for someone following AI. Open each chosen link to read the article.
Write a one-page briefing in Markdown with exactly this layout (the title is added separately, so start at story 1):

## 1. <Short headline>
<Exactly 2 sentences: what happened, and why it matters.>
[Read more](<link>) · <source>, <published date>

(repeat for stories 2 to 5, most important first)

Rules: only state facts from the articles. If you could not open an article, write the 2 sentences
from its title alone and keep them cautious. Output only the Markdown, nothing before or after it."

# Today's date from the computer's clock, e.g. "Sunday, 29 November 2026"
TODAY=$(date "+%A, %d %B %Y")

# Write the title with the date first, then add Claude's stories below it
printf "# AI News Briefing\n\n**%s**\n\n" "$TODAY" > briefing.md
claude -p "$PROMPT" --allowedTools "WebFetch" < news.json >> briefing.md

echo
echo "Done! Your briefing is in briefing.md"
