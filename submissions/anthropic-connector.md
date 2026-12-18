# Claude Connectors Directory (remote MCP connector)

**Where:** https://claude.ai/directory/manage → **Submit new** → **MCP connector**. Sign in with a paid plan (Pro, Max, Team or Enterprise). On Team or Enterprise an Owner submits. The listing belongs to that organization.
**Docs:** https://claude.com/docs/connectors/building/submission · review criteria: https://claude.com/docs/connectors/building/review-criteria

Test first: add the URL as a custom connector in Claude and run every tool once (step 8 asks you to confirm this).

## 1. Connection

- **URL:** `https://jobzeta.com/api/mcp`
- **URL type:** Universal URL

## 2. Tools

Tools, prompts and resources sync from the server. Check that each has a title and that only `create_alert` (if listed) is a write. The server marks lookups `readOnlyHint: true`; `create_alert` has `readOnlyHint: false`, `destructiveHint: false`, `openWorldHint: true`.

## 3. Listing

| Field | Value |
| --- | --- |
| Server name (≤100) | Jobzeta Job Search |
| One-liner (≤200) | Fresh jobs straight from employers' career sites, with the date each was first seen and a direct link to apply. |
| Categories (1–5) | Productivity, Research (closest available; there is no Jobs category) |
| Documentation URL | https://github.com/grecoman/jobzeta-mcp#readme |
| Privacy policy URL | https://jobzeta.com/privacy |
| Support contact | help@jobzeta.com (support page https://jobzeta.com/help) |
| Icon | `assets/icon-512.png` |
| URL slug (permanent) | `jobzeta` |

**Description (≤2,000):**

> Jobzeta pulls open jobs directly from employers' own career sites and hiring systems, like Workday, Greenhouse, Lever and iCIMS, instead of reposting other job boards. Ask Claude for roles by title, company, location, remote work, experience level or minimum salary, and see the newest postings first, with the date Jobzeta first spotted each one. Jobs the employer takes down drop out of results.
>
> Read a full job description before deciding, see everything a company has posted in the last 60 days, and go straight to the employer's own application page. Similar postings across locations are grouped so a list isn't one role repeated. Pay is shown as posted, and estimates are labeled as estimates.
>
> Results appear as interactive job cards: preview a job's details, page through more results, or open the posting on Jobzeta, which links to the employer's application. No Jobzeta account is needed.

**Screenshots (MCP Apps carousel, 3–5 PNGs ≥1000px, no prompt in the image):**

| File | Paired prompt |
| --- | --- |
| `assets/carousel/results-light.png` | Find remote senior product manager jobs in the US. |
| `assets/carousel/detail-light.png` | Show me the details of the first job. |
| `assets/carousel/results-dark.png` | Find remote senior product manager jobs in the US. |
| `assets/carousel/detail-dark.png` | Show me the details of the first job. |

## 4. Use cases

- **Primary use cases:** Search open jobs by title, company, location, remote status, experience level, posting age and minimum posted salary. See what a named company is hiring for. Read a job's full description and compare it with the user's background. Get the employer's application link.
- **What users need first:** Nothing. No account, plan or setup.
- **Reads or writes:** Reads public job data. The optional `create_alert` tool (off unless enabled) sends one confirmation email to an address the user gives, and nothing starts until they confirm on jobzeta.com.

**Example prompts (at least 3):**

1. Find remote product designer jobs posted in the last week and link me to the employer's application.
2. What is Stripe hiring for right now?
3. Show software engineering jobs in Austin whose salary range reaches $150,000 a year.
4. Read the first job's description and tell me which qualifications I'd need to work on.
5. Find data analyst openings in Chicago from the last 3 days.

## 5. Company

- **Company:** Avaronik LLC
- **Website:** https://jobzeta.com
- **Primary contact:** the submitter's name and email for review updates

## 6. Authentication

No authentication (`none`).

## 7. Data handling

- **Whose API:** Jobzeta's own. The server queries Jobzeta's database of postings that Jobzeta collects from employers' public career sites and applicant tracking systems.
- **Personal health data:** No.
- **Sponsored content:** No.
- **Data collected:** per call, the tool name, search terms and filters (title, company, location, remote, pay and experience filters, job id), result count, duration, AI app name, and the country/region/language the network edge reports, plus a daily keyed one-way hash of IP + date to group one caller's calls. Kept up to 400 days, used to see which jobs people look for and which we lack. IP addresses are used briefly in memory for rate limits and never stored. Profile text sent to `match_jobs` is used only for that ranking and isn't stored (only its length is logged). `create_alert` stores a keyed hash of the email address for 24 hours to prevent repeat sends. All of this is in the privacy policy's AI-assistant section.

## 8. Test & launch

Confirm that you ran every tool through a custom connector in Claude. Use [docs/test-cases.md](../docs/test-cases.md). Put no credentials in the portal; none are needed.

## 9. Compliance

Read and accept the 7 acknowledgments. Jobzeta does no financial transactions, AI media generation or conversation data collection. Public documentation is this repo's README.

## 10. Review and submit

Fix any quality warnings shown, then submit. New listings start as **Community**. Anthropic may escalate to **Verified** (a functional test). For anything stuck, email mcp-review@anthropic.com.

## Notes

- Anthropic recommends pairing this connector with the [plugin listing](anthropic-plugin.md) that points at the same URL.
- Claude calls the server from `160.79.104.0/21` and `153.61.208.0/20`. Jobzeta doesn't restrict by IP, so no change is needed.
