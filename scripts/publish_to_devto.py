import os
import pathlib
import sys
import frontmatter
import requests

api_key = os.environ["DEVTO_API_KEY"]
path = pathlib.Path(sys.argv[1])
post = frontmatter.load(path)

title = post.get("title")
if not title:
    raise SystemExit("Missing required frontmatter field: title")

article = {
    "title": title,
    "body_markdown": post.content.strip(),
    "published": os.environ.get("PUBLISH_LIVE", "false").lower() == "true",
    "tags": post.get("tags", [])[:4],
}
canonical_url = post.get("canonical_url")
if canonical_url:
    article["canonical_url"] = canonical_url
description = post.get("description")
if description:
    article["description"] = description
main_image = post.get("main_image")
if main_image:
    article["main_image"] = main_image

response = requests.post(
    "https://dev.to/api/articles",
    headers={
        "api-key": api_key,
        "accept": "application/vnd.forem.api-v1+json",
        "content-type": "application/json",
    },
    json={"article": article},
    timeout=45,
)
if not response.ok:
    raise SystemExit(f"DEV.to API error {response.status_code}: {response.text}")
result = response.json()
print(f"Created DEV.to article: {result.get('url', '')}")
print(f"Article ID: {result.get('id', '')}")
