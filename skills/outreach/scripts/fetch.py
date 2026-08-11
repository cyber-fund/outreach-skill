#!/usr/bin/env python3
"""Fetch LinkedIn profile + posts via linkdapi for outreach context.

Usage:
    python3 fetch.py <linkedin-url-or-username>

Outputs structured profile context as text to stdout.
Caches raw data to <project-root>/tmp/outreach/{username}_profile.json and
<project-root>/tmp/outreach/{username}_posts.json.
Requires LINKDAPI_API_KEY in environment or project .env file.
"""
import asyncio
import json
import os
import re
import sys

_script_dir = os.path.dirname(os.path.abspath(__file__))
_skill_dir = os.path.abspath(os.path.join(_script_dir, '..'))
_project_root = os.path.abspath(os.path.join(_skill_dir, '..', '..', '..'))
_tmp_dir = os.path.join(_project_root, 'tmp', 'outreach')
_env_path = os.path.join(_project_root, '.env')

if os.path.exists(_env_path):
    with open(_env_path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                key, _, val = line.partition('=')
                val = val.strip().strip('"').strip("'")
                if key.strip() not in os.environ:
                    os.environ[key.strip()] = val


def extract_username(url_or_username: str) -> str:
    m = re.search(r'linkedin\.com/in/([^/?#]+)', url_or_username)
    if m:
        return m.group(1).rstrip('/')
    return url_or_username.strip().rstrip('/')


def normalize_profile(raw: dict) -> dict:
    d = raw.get('data', raw) if isinstance(raw, dict) else raw
    if not d:
        return {}

    profile = {
        'username': d.get('username', ''),
        'fullName': d.get('fullName', '') or f"{d.get('firstName', '')} {d.get('lastName', '')}".strip(),
        'headline': d.get('headline', ''),
        'summary': d.get('summary', ''),
        'location': d.get('geo', {}).get('full', '') if isinstance(d.get('geo'), dict) else str(d.get('geo', '')),
        'industry': d.get('industry', ''),
        'followerCount': d.get('followerCount', 0),
    }

    positions = d.get('fullPositions', []) or d.get('position', [])
    profile['experience'] = []
    for pos in positions:
        start = pos.get('start', {})
        end = pos.get('end', {})
        start_str = f"{start.get('year', '')}-{start.get('month', 0):02d}" if start.get('year') else ''
        end_str = f"{end.get('year', '')}-{end.get('month', 0):02d}" if end.get('year') else ''
        profile['experience'].append({
            'title': pos.get('title', ''),
            'company': pos.get('companyName', ''),
            'description': pos.get('description', ''),
            'start': start_str,
            'end': end_str or 'present',
        })

    profile['education'] = []
    for edu in d.get('educations', []):
        profile['education'].append({
            'school': edu.get('schoolName', ''),
            'degree': edu.get('degree', ''),
            'field': edu.get('fieldOfStudy', ''),
        })

    skills = d.get('skills', [])
    profile['skills'] = [s.get('name', s) if isinstance(s, dict) else str(s) for s in skills]

    return profile


def normalize_posts(raw_posts: list) -> list:
    posts = []
    for p in raw_posts:
        if not isinstance(p, dict):
            continue
        date_info = p.get('postedDate', {}) or {}
        if isinstance(date_info, dict):
            date_str = date_info.get('fullDate', '') or ''
        else:
            date_str = str(date_info)
        posts.append({
            'text': p.get('text', ''),
            'date': date_str[:10] if date_str else '',
            'reactions': p.get('totalReactionCount', 0) or 0,
            'comments': p.get('commentsCount', 0) or 0,
        })
    return posts


def build_context(profile: dict, posts: list) -> str:
    parts = []
    parts.append(f"# {profile.get('fullName', 'Unknown')}")
    if profile.get('headline'):
        parts.append(f"**Headline:** {profile['headline']}")
    if profile.get('summary'):
        parts.append(f"\n**Summary:** {profile['summary'][:500]}")
    if profile.get('location'):
        parts.append(f"**Location:** {profile['location']}")
    if profile.get('industry'):
        parts.append(f"**Industry:** {profile['industry']}")
    parts.append("")

    if profile.get('experience'):
        parts.append("## Experience")
        for e in profile['experience'][:6]:
            end = e.get('end', '') or 'present'
            parts.append(f"- **{e.get('title', '')}** at {e.get('company', '')} ({e.get('start', '')}..{end})")
            if e.get('description'):
                parts.append(f"  {e['description'][:200]}")
        parts.append("")

    if profile.get('education'):
        parts.append("## Education")
        for e in profile['education'][:3]:
            line = f"- {e.get('school', '')}"
            if e.get('degree') or e.get('field'):
                line += f", {e.get('degree', '')} {e.get('field', '')}".rstrip()
            parts.append(line)
        parts.append("")

    if profile.get('skills'):
        parts.append(f"## Skills\n{', '.join(profile['skills'][:15])}")
        parts.append("")

    if posts:
        texts = [p for p in posts if p.get('text', '').strip()]
        if texts:
            parts.append("## Recent Posts")
            for p in texts[:10]:
                parts.append(f"- {p['text'][:300]}")
                parts.append(f"  ({p.get('reactions', 0)} reactions, {p.get('comments', 0)} comments)")
            parts.append("")

    return "\n".join(parts)


async def fetch(username: str) -> tuple[dict, list]:
    from linkdapi import AsyncLinkdAPI

    api_key = os.environ.get('LINKDAPI_API_KEY')
    if not api_key:
        print("Error: LINKDAPI_API_KEY not set", file=sys.stderr)
        sys.exit(1)

    api = AsyncLinkdAPI(api_key=api_key)
    try:
        print(f"Fetching profile: {username}...", file=sys.stderr)
        raw_profile = await api.get_full_profile(username=username)
        if not raw_profile:
            print(f"Error: Could not fetch profile for {username}", file=sys.stderr)
            sys.exit(1)

        profile = normalize_profile(raw_profile)
        d = raw_profile.get('data', raw_profile) if isinstance(raw_profile, dict) else None
        urn = d.get('urn', '') if d else ''

        print(f"Fetching posts (2 pages)...", file=sys.stderr)
        raw_posts = []
        if urn:
            cursor = ''
            for page in range(2):
                try:
                    resp = await api.get_all_posts(urn=urn, cursor=cursor, start=page * 20)
                    data = resp.get('data', resp) if isinstance(resp, dict) else resp
                    if isinstance(data, dict):
                        items = data.get('posts', [])
                        cursor = data.get('cursor', '')
                    else:
                        items = data if isinstance(data, list) else []
                    raw_posts.extend(items)
                    await asyncio.sleep(1.1)
                except Exception as e:
                    print(f"  Page {page + 1} posts: {e}", file=sys.stderr)

        posts = normalize_posts(raw_posts)

        os.makedirs(_tmp_dir, exist_ok=True)
        with open(os.path.join(_tmp_dir, f"{username}_profile.json"), 'w') as f:
            json.dump(profile, f, indent=2, default=str)
        with open(os.path.join(_tmp_dir, f"{username}_posts.json"), 'w') as f:
            json.dump(posts, f, indent=2, default=str)

        return profile, posts
    finally:
        await api.close()


async def main(url_or_username: str):
    username = extract_username(url_or_username)
    profile, posts = await fetch(username)
    context = build_context(profile, posts)
    print(context)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 fetch.py <linkedin-url-or-username>", file=sys.stderr)
        sys.exit(1)
    asyncio.run(main(sys.argv[1]))
