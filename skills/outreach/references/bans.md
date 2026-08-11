# Outreach Ban Lists

Every entry below blocks output. On a match: rewrite, do not truncate or soften.
Grouped by failure mode so a violation traces back to why it fails.

## 1. CTAs

Vague, presumptuous, or supplicant closers. The CTA must reference something specific
from the profile - if it could close a message to anyone in their field, it is banned.

- "compare notes" / "comparing notes" (notes about what? says nothing)
- "worth a chat" / "worth a conversation" (presumptuous)
- "happy to discuss" / "happy to share" / "happy to explore" (passive, supplicant)
- "interested to discuss" / "interested to connect" (generic)
- "open to a quick call" / "open to a quick chat"
- "worth 15 min?" / "worth 20 min?" / any time-boxed meeting ask
- "let's chat" / "jump on a call" / "book time with me"
- "let me know if this resonates"
- Promising to send something unspecified ("share our deck", "send over some materials")

Working CTAs ask a question they would want to answer, or state a concrete next step:

- "Curious what that does to your [specific thing they own]"
- "Is [specific thing] on the roadmap?"
- "Worth a reply if that's in scope" (only when the body encoded opportunity - see 4)

## 2. Openers

The first sentence is the entire hook. These waste it.

- "I'd love to connect" / "Would love to connect"
- "I came across your profile" / "I stumbled on your profile"
- "Hope you're doing well" / "Hope this finds you well"
- "Reaching out because"
- "I know you're busy, but"
- "Have you considered..." and other scripted openers that signal a template
- Career-arc narration: "From [old company] to [new company], you've..." - they know
  their own resume; this reads as AI-generated spam and burns the preview window
- Any greeting-only first clause

## 3. Register - jargon and pipeline-speak

Banned outright. These are sender-org vocabulary leaking into a peer note:

- "your book" / "your pipeline" / "your reach" / any "your [NOUN]" where NOUN is
  sales-industry shorthand for the person's relationships
- "closes this" / "the warm reach that closes this"
- "on the other side of" (a pitch / the table)
- "you bring the intro, we run the demo" - or any operational split of duties
- "exactly who buys this" / "exactly the channel"
- "synergy" / "synergies"
- "touch base" / "circle back"

Also banned: domain jargon the recipient would not use themselves. If a term does not
belong in their own vocabulary when they describe their work to a peer, it does not
belong in the message. Match their register, do not perform expertise at them.

## 4. Us-POV framing

The recipient must be the actor whose position realizes value, never a thing we want.
If the opener names our goals, rewrite from their side.

- "the channel we want" / "the setup we need" / "the book we're looking for"
- "exactly the [buyers/partners/people] we need"
- "the right vehicle for this"
- "you're exactly who we're looking for"
- Any sentence where the recipient is the object of our sentence rather than the
  subject of theirs

Test: does the body imply value *for them*, or describe *our market-mapping*? A message
that encodes no upside for the reader fails regardless of how soft the CTA is.

## 5. Flattery and credential-stacking

Show, do not tell. The hook plus a concrete claim does the credibility work.

- "impressive" / "stellar" / "groundbreaking" / "incredible" / "amazing"
- "I've been following your work" (unverifiable, and says nothing)
- "I loved your post about X" - replace with what the post's argument connects to
- "your impressive track record" / "your stellar career"
- Any adjective-stacked praise of the person rather than engagement with their idea

## 6. Typography and cognitive load

- Em-dashes (project-wide rule, and an AI writing tell). Use periods, commas, semicolons
- Emojis
- More than one exclamation mark
- More than one question mark
- Any sentence over 20 words
- Compound noun chains of 3 or more stacked nouns
- Ambiguous pronouns: "this", "that", "it" with no clear antecedent
- Sub-clauses that require inference to parse

## 7. Machine cadence

These pass every other check and still read as generated. They are failures of rhythm
and structure, not vocabulary, so a phrase-level sweep will not catch them. Read the
draft aloud before shipping.

- **The bolted-on credential clause.** A self-contained "I'm at [firm], we [do thing]"
  dropped between the hook and the ask, identical across variants with only the hook
  swapped. If the clause could be lifted out and pasted into a different message
  unchanged, it is a slot, not a sentence. Fold who you are into what you are saying,
  or cut it.
- **The colon-pivot reveal.** "The rigour is the problem: it reads as a report."
  Setup, colon, reframe. Thought-leader cadence. Once per message at most, never twice.
- **Aphorisms written to be quotable.** "That instinct is rarer than the robot data."
  Nobody texts an epigram to a stranger. If a line sounds like it wants to be
  screenshotted, cut it.
- **Uniform sentence length.** Every sentence landing at 12..18 words is a machine
  signature. Real writing is lumpy. Vary it, and let at least one fragment stand.
- **Describing their work back to them.** They know what they built. A sentence that
  only restates their own project, however accurately, is padding that demonstrates
  research rather than saying anything. React to the work instead.
- **Evidence-stacking in a single clause.** "single-source counts across 357 companies,
  with confidence levels on every figure" performs the reading rather than using it.
  One fact, deployed, beats three listed.

Structural test across variants: lay the drafts side by side and compare skeletons,
not words. Same beat order (observation, credential, question) in all three means one
message written three times. Rewrite until the shapes differ.

## 8. Hook sources

Never hook on:

- Follower count, "Top Voice" status, connection count, or similar platform metrics
- A career arc or biographical summary
- Reshared content. If a post reads as an amplification of someone else's work
  (announcements about a third party, congratulations, "sharing this from..."),
  it is not their idea. Attributing it as "your work on X" is factually wrong and
  destroys credibility on first read. Only hook on content they authored.
- Publications or projects where you have not verified they are an author
- Anything you cannot source to a specific line in the fetched profile or posts

## 9. Factual integrity

- **No fabricated URLs.** Every link must be copy-pasted from fetched data. Never
  construct a LinkedIn activity URL - invented IDs are trivially detectable.
- **No fabricated referrers.** "X suggested I reach out", "intro via X", "X connected
  us", "X recommended we chat" - only if a real introduction is documented. Being
  found through someone's network is data provenance, not a referral. Never surface
  that person's name in the message.
- **Quotes are verbatim.** If quotation marks appear, the text is copy-pasted. To
  shorten, use [...] or drop the quotation marks and paraphrase.
- **No invented company events.** Acquisitions, layoffs, funding, tool changes,
  partnership shifts - only if sourced from their own posts or a linked article.
- **"Recent" means under 6 months.** Otherwise name the actual date or drop the
  temporal qualifier. Referencing a job change from a year ago as news reads as
  catching up on stale gossip. Prefer current-time anchors (their ongoing role,
  active project) over dated transitions older than 60 days.
- **No third-party company names.** Do not name other companies, their products, or
  their internal projects. Safe to name: the recipient's own employer, open-source
  projects, our own side, academic institutions.
- **No inferred technical internals.** Describe their tool at the level you can verify
  from their own description. Do not characterize how a method works if you have not
  read the source.
- **Mark inference as inference.** "likely uses" not "uses" when reasoning from
  their employer or role rather than a stated fact.

## 10. Claim scope

Do not claim outcomes that belong to the recipient's own work. Before writing any
"we [verb] your [noun]" sentence, check whether the noun is something we actually
deliver or something they own and operate.

Banned shape: "we improve your [their process]", "we cut your [their metric]",
"we deliver [their business outcome]". The value sentence can describe what they gain;
the delivery sentence must stay in our lane.

Quantitative claims: never pair a specific multiplier with a baseline it was not
measured against. A number without a verified baseline is a fabrication with a decimal
point. If the baseline is uncertain, drop the number and make the qualitative claim.

## 11. Tactics excluded by policy

Never suggest, and never let these shape a rewrite:

- Volume and sequencing tactics: "5 touchpoints", "10-day cadence", "follow-up drip"
- Personalization-at-scale with swapped-in tokens
- Fake urgency: "closing out the quarter, wanted to reach you first"
- Subject-line hacks (category-wrong - connection requests have no subject line)
