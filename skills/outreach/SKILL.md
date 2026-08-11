---
name: outreach
description: Craft a personalized outreach message (<300 chars) from a LinkedIn profile. Fetches profile via linkdapi, extracts wisdom, and generates a cold outreach message. Outreach = write the message; to score the founder use vc-founder-analysis.
---

# Outreach

Craft a personalized cold outreach message under 300 characters from a LinkedIn profile URL.

## When to Use

- Cold outreach to founders, operators, or investors
- Personalized LinkedIn connection requests
- Short intro messages that reference specific details from the person's profile

## Input

```
/outreach <linkedin-url-or-username> ["outreach context"]
```

- **Required:** LinkedIn profile URL or username
- **Optional:** Outreach context in quotes - what you're offering, selling, or looking for. This shapes the connection point in the message. Examples:
  - `"We invest in early-stage infra startups and help with GTM"`
  - `"Looking for technical advisors for our portfolio companies"`
  - `"Hiring senior ML engineers for a stealth project"`

If no context is provided, craft the message as a general peer-to-peer connection request based on shared interests found in the profile.

## Pipeline

### Step 1: Fetch LinkedIn Data

Run the fetch script (from the project root, using the project-root venv) to get profile + recent posts:

```bash
.venv/bin/python .claude/skills/outreach/scripts/fetch.py "<linkedin-url-or-username>"
```

This outputs structured profile context (experience, education, posts) to stdout and caches raw data in `tmp/outreach/`.

### Step 2: Extract Wisdom

Apply the following extraction to the fetched profile data. Do NOT invoke the extract-wisdom skill - use these instructions inline.

From the profile data, extract:

1. **Key ideas** - What this person cares about, builds, or advocates for (from posts, headline, summary)
2. **Notable quotes** - Exact phrases from their posts that reveal personality or values
3. **Interests & themes** - Recurring topics across their experience and content
4. **Unique angles** - What makes this person's background or perspective distinctive

Focus on specificity: generic observations ("experienced leader") are useless. Find the detail that only applies to this person.

**Authored vs reshared.** The fetch script does not tag reposts, so judge from the text. A post that congratulates a third party, announces someone else's work, or reads as amplification ("sharing this from...", "great to see the team at X...") is not their idea. Note these separately as interests - they are useful context but never outreach hooks. Attributing reshared content as "your work on X" is factually wrong.

### Step 3: Depth Gate (blocks generation)

Before writing anything, confirm the extracted wisdom yields **at least 2 specific signals** you can reference by name:

- A named project, tool, product, or dataset they work on
- A specific post or article where they took a position
- A stated problem, bottleneck, or opinion in their own words
- A named company, team, or role with a concrete scope

If you cannot name their specific work in the first 100 characters, the message will read as a template. Do **not** fall back to a generic message. Instead output:

```
## BLOCKED: insufficient signal

Profile yields fewer than 2 specific signals. [What is missing.]
Options: supply context manually, or pick a different target.
```

A connection request is one-shot and irreversible. A generic message is worse than no message.

### Step 4: Craft Outreach Message

Using the extracted wisdom and the user's outreach context (if provided), write a personalized outreach message. The outreach context defines what you're offering or looking for - weave it naturally into the message by connecting it to something specific from the person's profile.

**Win the preview.** LinkedIn truncates connection requests after roughly 100 characters behind a "...more" link. The first 100 characters are the entire hook - if they do not earn the click, the rest is never read. That window must carry (a) a specific reference to their work, named, and (b) enough intrigue to expand. Never spend it on a greeting, your credentials, or a recap of their career.

**Rules:**

1. **Under 300 characters** - strict limit, count carefully. Target under 250; tightness signals respect for their time.
2. **Lead with their work, named** - their project, tool, post, or a specific claim about it. Not their resume, not their title.
3. **Encode opportunity for them** - the recipient is the actor whose position realizes value. "Your work on X puts you in front of Y" reads as a peer note; "you're exactly the person we need" reads as market-mapping.
4. **One idea per message** - the 300-char limit enforces this. A sharp single hook beats three diluted ones.
5. **End with a lightweight, specific ask** - something they would actually want to answer.
6. **Write as a peer, not a fan** - signal competence through specificity, not enthusiasm.

**Tone:** Direct, specific, curious. Like a text from a smart colleague, not a LinkedIn sales pitch.

**Bans:** Read `references/bans.md` before drafting. It covers banned CTAs, openers, register and jargon, us-POV framing, flattery, typography, machine cadence, hook sources, factual integrity, and claim scope. Every entry blocks output - on a match, rewrite rather than soften.

**Sound like a person.** The bans catch bad phrases; they do not catch bad rhythm. A draft can clear every list and still read as generated. Vary sentence length and let at least one fragment stand. Do not restate their work back to them - react to it. Never bolt on a self-contained "I'm at [firm], we [do thing]" clause between the hook and the ask; fold who you are into what you are saying, or leave it out. See `references/bans.md` section 7.

### Step 5: Verify (hard gates)

Check each variant against all of these. Any failure means rewrite, never truncate - truncation produces broken text mid-word.

1. **Character count under 300.** Count exactly, then recount after any rewrite.
2. **Ban sweep.** Walk `references/bans.md` section by section. Explicitly confirm sections 1..7 (CTA, opener, register, us-POV, flattery, typography, machine cadence) - these are the frequent failures.
3. **Read-aloud test.** Would a person text this? Check for the machine signatures in section 7: a liftable credential clause, uniform sentence length, an aphorism, or a sentence that only describes their work back to them. Then compare the three variants by skeleton - same beat order in all three means one message written three times.
4. **Preview test.** Read only the first 100 characters. Do they name something specific to this person, and would they earn a click?
5. **Specificity test.** Would this message work for anyone else in their field? If yes, it is too generic.
6. **Prospect-POV test.** Does the first sentence describe something they care about, or something we want? If the latter, flip it to their side.
7. **Sourcing.** Every specific claim traces to a line in the fetched profile or posts. Unverifiable claim means rewrite the claim or drop the variant.
8. **Recipient/sender ratio.** Count "you"/"your"/their named entities against "I"/"we"/"our"/"us". Target 2:1 or better. Failing this almost always means the message is about us.

## Output Format

Only the literal message goes in blockquotes. No `> Why:`, `> Based on:`, or any other blockquoted metadata - the blockquote is what gets pasted into LinkedIn.

```
## Outreach for [Full Name]

### Profile Highlights
- [3..5 bullet points of extracted wisdom/key details]

### Selected message ([N] chars)

> [The outreach message]

### Why this hook
[1..2 sentences on which specific signal was referenced and why it creates a connection point]

### Sources
| Reference | Where it came from |
|---|---|
| [phrase as it appears in the message] | [post date, experience entry, or profile field] |

### Variants considered

**Variant 1: [2..4 word hook label]**
> [message text only]
[N] chars | Based on: [signal]

**Variant 2: [2..4 word hook label]**
> [message text only]
[N] chars | Based on: [signal]

**Variant 3: [2..4 word hook label]**
> [message text only]
[N] chars | Based on: [signal]
```

Produce **3 structurally distinct variants**, ranked, and select one. Distinct means different skeletons, not the same sentence shape with swapped details:

1. **Work hook** - lead with their named project or tool plus a sharp observation about it
2. **Problem hook** - lead with a specific problem in their domain, then bridge
3. **Provocation hook** - a defensible claim about a limitation in their current approach, framed as a question

Variant headings take a short descriptive label. Never `(selected)` or `(recommended)` in the heading, never a bare `Variant 1:` with no label.

## Examples

Good (208 chars, names their framework in the preview window, engages the argument, specific question):
> Your "time-to-first-value" screen for infra deals cuts against how most funds score developer tools. We use something similar and keep hitting the same edge case: usage-based pricing. Where do you land on it?

Bad (generic, no specificity, banned closer):
> Hi! I'm an investor at cyber.fund and I'd love to connect. Your experience in venture is impressive. Would you be open to a quick chat?

Bad (specific but ends on a banned CTA, and the opener praises rather than engages):
> Your framework for evaluating infra deals through "time-to-first-value" resonated - we use similar thinking at cyber.fund when scoring developer tools. Would love to compare notes sometime.

Good (283 chars, human cadence - opens on their own finding, a two-word fragment, the sender folded into the sentence rather than bolted on, and an ask about their business. Over the 250 target: the cadence is worth the length here, but tightening it further would be better still):
> Atlas buys nothing in China and still lands at 15.2%. The magnets. I've been looking at hardware supply chains from the investing side at cyber.fund and that number reframes the whole sovereignty pitch. Is anyone paying for the BOM layer yet, or is it still the catalogue that sells?

Bad (same facts, machine cadence - every sentence 12..18 words, a liftable credential clause in the middle, an aphorism, and a first sentence that just describes their work back to them):
> Your MCP endpoint on the 34-humanoid catalogue is independent supply-chain data an agent can query. That instinct is rarer than the robot data. I'm at cyber.fund, we back AI-native founders. Curious what your usage looks like since MCP access opened.

## Requirements

- `LINKDAPI_API_KEY` environment variable (or in project `.env`)
- `linkdapi` Python package installed in the project-root `.venv` (`uv pip install linkdapi`)
