import os
import pathlib
import sys
import markdown
import frontmatter
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

required = ["GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", "GOOGLE_REFRESH_TOKEN", "BLOGGER_BLOG_ID"]
missing = [name for name in required if not os.environ.get(name)]
if missing:
    raise SystemExit("Missing GitHub Actions secrets/variables: " + ", ".join(missing))

article_path = pathlib.Path(sys.argv[1])
post = frontmatter.load(article_path)
title = post.get("title")
if not title:
    raise SystemExit("Article frontmatter must include a title.")

html_body = markdown.markdown(post.content, extensions=["extra", "sane_lists"])
credentials = Credentials(
    token=None,
    refresh_token=os.environ["GOOGLE_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["GOOGLE_CLIENT_ID"],
    client_secret=os.environ["GOOGLE_CLIENT_SECRET"],
    scopes=["https://www.googleapis.com/auth/blogger"],
)
credentials.refresh(Request())
service = build("blogger", "v3", credentials=credentials, cache_discovery=False)

resource = {
    "title": title,
    "content": html_body,
}
labels = post.get("labels", [])
if labels:
    resource["labels"] = labels[:20]

publish_live = os.environ.get("PUBLISH_LIVE", "false").lower() == "true"
result = service.posts().insert(
    blogId=os.environ["BLOGGER_BLOG_ID"],
    body=resource,
    isDraft=not publish_live,
).execute()

print("Blogger post created: " + result.get("url", "(URL not returned)"))
print("Post ID: " + str(result.get("id", "")))
