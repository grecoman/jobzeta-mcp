# OpenAI plugin directory (ChatGPT and Codex)

**Where:** https://platform.openai.com/plugins → **Upload new or existing plugin**. One listing serves ChatGPT and Codex.
**Docs:** https://developers.openai.com/plugins/deploy/submission · guidelines: https://developers.openai.com/apps-sdk/app-submission-guidelines

**Who:** an organization owner or a member with the Apps Management Write role. First complete individual or business verification in the Platform's organization settings. The listing shows the verified name, so Avaronik LLC needs business verification.

## Blocker: widget upsell

The job cards' main action is **Tailor & apply · Pro**, which links to a paid Jobzeta feature, with a "Stand out…" nudge under the first card. There is no direct Apply button. The guidelines don't allow ads, upsells or checkout links inside a plugin, and they don't allow the ChatGPT version to be worse than what users get elsewhere. Before submitting, either restore a direct **Apply** button (`apply_url`) and remove the Pro button and nudge from the MCP widget, or expect a rejection. Text results already include `apply_url`.

## The package

`python scripts/build.py --live --release` builds `dist/jobzeta-openai-plugin-<version>.zip` from [openai/](../openai) plus the shared skill:

```
plugin.json        name, version, listing (interface), review cases, publication
mcp.json           streamable-http https://jobzeta.com/api/mcp, auth none
assets/            logo.png 512, logo-dark.png 512, composer.png 128, composer-dark.png 128
skills/jobzeta-job-search/SKILL.md
```

Listing values (all in `plugin.json`):

| Field | Value | Limit |
| --- | --- | --- |
| displayName | Jobzeta Job Search | 30 |
| shortDescription | Jobs straight from employers | 30 |
| category | Productivity | fixed list; no Jobs category |
| capabilities | Read | |
| developerName | Avaronik LLC | must match the verified identity |
| starter prompts | 3, each ≤128 characters | |
| brandColor / brandColorDark | #18A35A (3.3:1 on white, 4.9:1 on #212121) | ≥2:1 |
| website / support / privacy / terms | jobzeta.com, jobzeta.com/help, /privacy, /terms | |
| countries | `[]` (no restriction) | |
| review cases | 5 positive, 3 negative | exactly |

Before building the release ZIP, replace `demo_recording_url` (currently a TODO) with the demo video URL.

## Steps

1. **Upload** the ZIP and choose the verified developer identity. Fix any metadata or skill findings; the skill scan can take up to 2 hours.
2. **MCPs → Connect** `https://jobzeta.com/api/mcp` with **No authentication**.
3. **Verify Domain.** Copy the token, set `OPENAI_APPS_CHALLENGE` to it on the Render web service, wait for the deploy, check `https://jobzeta.com/.well-known/openai-apps-challenge`, then select Verify.
4. **Wait for the tool scan** to list every tool. Each tool has a title, explicit `readOnlyHint`/`destructiveHint`/`openWorldHint` and an `outputSchema`. If asked to justify annotations:
   - `search_jobs`, `company_jobs`, `get_job`, `match_jobs`: read only; they look up Jobzeta's own index of postings, so `openWorldHint` is false. Nothing is changed or deleted.
   - `create_alert`: not read-only because it sends one confirmation email to the address the user gives (`openWorldHint` true). It is not destructive. Nothing starts until the recipient confirms.
5. **Review details:**
   - The test cases come from the ZIP.
   - **Reviewer access:** "No account or credentials are needed. All tools work without sign-in."
   - **Iframes:** none. The widget makes no network requests; it loads logos only from `img.logo.dev` and `www.google.com` (favicon fallback). Its `openExternal` destinations are jobzeta.com and employer apply links.
   - **Release notes** come from the ZIP.
6. **Submit for review** and complete the attestations. You'll get an email with a Case ID. Only one review can be open per plugin.
7. **Publish.** Once approved, open the version and choose **Publish plugin**. Codex can take up to 6 hours to show it.

## After publishing

- Server tool changes go live after the daily rescan, or click **Rescan** after a deploy. New tools wait for approval.
- Changing listing text, assets or the skill needs a new ZIP and review. Changing the server URL needs OpenAI support.
