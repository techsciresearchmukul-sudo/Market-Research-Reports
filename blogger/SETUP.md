# Blogger publishing automation

This repository includes a manual GitHub Actions workflow that creates Blogger posts from Markdown files.

## Required GitHub Actions configuration

Add these repository secrets under Settings → Secrets and variables → Actions:

- `GOOGLE_CLIENT_ID`
- `GOOGLE_CLIENT_SECRET`
- `GOOGLE_REFRESH_TOKEN`

The existing Blogger Blog ID is already configured in the workflow, so no Blog ID variable is needed.

Use a Google OAuth 2.0 Web/Desktop client configured in Google Cloud Console. Enable the Blogger API v3, configure the OAuth consent screen, and obtain a refresh token for the Google account that owns the Blogger blog with the scope `https://www.googleapis.com/auth/blogger`. Never commit credentials or paste them into chat.

Find the blog ID from the Blogger API `blogs.getByUrl` response or the Blogger dashboard/API details for the blog.

## Run

Open Actions → Publish Markdown to Blogger → Run workflow. Keep `publish_live=false` for a draft first. Set it to true only when ready to publish publicly.

Article files should include YAML frontmatter with a `title`; optional `labels` are supported.
