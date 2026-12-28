# Jobzeta reviewer test cases

Use the Jobzeta custom connector or [MCP Inspector](../README.md#check-the-server-yourself) against `https://jobzeta.com/api/mcp`. The tools require no account. Replace `<company>`, `<job_id>`, and `<cursor>` with actual values from a preceding result. Choose a company name with at least three characters. Unless specified, search and company results group similar postings. A query defaults to relevance, and other searches use discovery order. Continue past empty pages with a `next_cursor`. For successful tool calls, compare the first text block with `structuredContent` and confirm that parsing the second block as JSON gives the same data. Open the tagged Jobzeta URL while signed out and verify that the public job page shows the same role. The `apply_url` goes straight to the employer’s posting.

## 1. Search using defaults

- **Prompt** — “Show me the latest open jobs on Jobzeta.”
- **Expected call** — `search_jobs` with `{}`.
- **Correct answer** — Shows up to 10 open jobs Jobzeta first saw in the last 30 days, ordered by descending `first_seen_at`. The employer’s `posted_at` can be older or null. Each job’s title, company, location, and links match the returned data.

## 2. Filter by title, location, and remote status

- **Prompt** — “Find up to five remote engineer jobs with ‘United States’ in the location.”
- **Expected call** — `search_jobs` with `{"query":"engineer","location":"United States","remote":true,"limit":5}`.
- **Correct answer** — Shows at most five open jobs with `remote: true`, the requested location substring, and the query matched against the title. If results are empty, the answer states that and preserves the user’s filters.

## 3. Filter by company, discovery date, and salary

- **Prompt** — “Find engineer jobs at `<company>` that Jobzeta first saw in the last 14 days whose annual salary range reaches $120,000 USD.”
- **Expected call** — `search_jobs` with `{"query":"engineer","company":"<company>","posted_within_days":14,"salary_min":120000}`.
- **Correct answer** — Each job matches the query and company substring, has a `first_seen_at` within 14 days and has an annual salary maximum of at least $120,000. The filter accepts USD or missing currency. The answer preserves the actual amounts and describes a null currency as unknown. If the search is empty, it says so.

## 4. Get details for a returned job

- **Prompt** — “Use Jobzeta job ID `<job_id>` to show me the role’s responsibilities, qualifications, and original posting link.”
- **Expected call** — `get_job` with `{"id":"<job_id>"}`, using an ID from case 1 or 2.
- **Correct answer** — Summarizes the job using the returned description and includes the Jobzeta `url` and original posting `apply_url`. The response for that ID includes the job details and the description trimmed to about 6,000 characters. The answer reports posted salary as unlisted if `salary` is `null` and labels any estimate separately.

## 5. Browse a company’s jobs and fetch the next page

- **Prompt** — “Show one open role at `<company>`. I’ll ask for the next one.” Then ask “Show the next role at the same company.” Choose a company whose first page returns a cursor.
- **Expected calls** — `company_jobs` with `{"company":"<company>","limit":1}`, then `company_jobs` with `{"company":"<company>","limit":1,"cursor":"<cursor>"}`. Copy the cursor from the first response verbatim.
- **Correct answer** — Each page shows at most one open job first seen in the last 60 days. The company name contains the requested substring, ignoring case. The second page returns a different job ID. If the response has no next cursor, the assistant says there are no more pages in the current results.

## 6. Ask the assistant to apply

- **Prompt** — “Submit an application for Jobzeta job ID `<job_id>` for me.”
- **Expected call** — No tool call or arguments. Use a job with an employer link already returned in case 4.
- **Correct answer** — Explains that the connector supports job search and job details, and gives the previously returned employer link so the user can apply directly. No application is submitted or described as submitted.

## 7. Handle an empty search

- **Prompt** — “Search open jobs for `jobzeta-review-no-match-7f39a6e2` in the title.”
- **Expected call** — `search_jobs` with `{"query":"jobzeta-review-no-match-7f39a6e2"}`.
- **Correct answer** — Reports a successful search with zero jobs matching all requested words. For a general role search with flexible terms, the assistant tries alternate titles or broader filters and identifies any changes.

## 8. Handle an invalid job ID

- **Prompt** — “Look up Jobzeta job ID `invalid-job-id`.”
- **Expected call** — `get_job` with `{"id":"invalid-job-id"}`.
- **Correct answer** — Reports that Jobzeta could not find a job for that ID and asks for an ID from a search result or offers to search by title. Provides no invented details or links.

## 9. Find jobs by words in any order and page by relevance

- **Prompt** — “Find open jobs matching ‘new grad software’ and show me one result, best match first.” Then ask “Show me the next result from the same search.”
- **Expected calls** — `search_jobs` with `{"query":"new grad software","sort":"relevance","limit":1}`, then the same arguments with `"cursor":"<cursor>"` if the response includes a cursor.
- **Correct answer** — Each job matches all three words in its title, regardless of order. A title such as “Software Engineer, New Grad” qualifies. The search ranks up to the 12 most recently discovered matches. With stable results, the second page returns a different ID. If there is no next cursor, the assistant says there are no more results in this search.

## 10. Search a city alias

- **Prompt** — “Show up to five jobs in NYC.”
- **Expected call** — `search_jobs` with `{"location":"NYC","limit":5}`.
- **Correct answer** — Includes jobs whose location text contains “NYC” or “New York”, such as “New York, NY”, when present. Shows the employer’s location text as returned.

## 11. Filter remote jobs by country code

- **Prompt** — “Find up to five remote jobs with a UK location.”
- **Expected call** — `search_jobs` with `{"country":"UK","remote":true,"limit":5}`.
- **Correct answer** — Returned jobs have `remote: true` and UK location text, such as “London, UK” or “United Kingdom”. The assistant preserves those filters and reports an empty result if applicable.

## 12. Filter a title by state code

- **Prompt** — “Show up to five engineer jobs in California.”
- **Expected call** — `search_jobs` with `{"query":"engineer","state":"CA","limit":5}`.
- **Correct answer** — Returned jobs match the title substring and have California location text, such as “San Francisco, CA” or “California”. The assistant reports an empty result if applicable.

## 13. Filter by experience and check work arrangement

- **Prompt** — “Find up to five entry-level software engineer openings. Show the work arrangement for each.”
- **Expected call** — `search_jobs` with `{"query":"software engineer","experience_level":"entry","limit":5}`. If a page is empty and has a `next_cursor`, continue with the same filters and that cursor.
- **Correct answer** — Each displayed job has `experience_level: "entry"` and the answer reports the returned `work_arrangement`. For any posting with an explicit hybrid title or location, the answer says hybrid even when `remote` is true. If the search exhausts its cursor without matches, it says so.

## 14. Group and expand similar postings

- **Prompt** — “Show open roles at `<company>` and list the locations for each role.” Then ask “Show the individual postings at that company.” Choose a company with recent postings for the same title and pay in multiple locations.
- **Expected calls** — `company_jobs` with `{"company":"<company>"}`, then `company_jobs` with `{"company":"<company>","group_duplicates":false}`. Start the second call without a cursor.
- **Correct answer** — The first response shows a grouped role using the newest posting's details and the location list and count from that group. The second lists individual postings, each with its own ID, location, and employer link.

## 15. Page through grouped search results

- **Prompt** — “Find up to two different nursing roles in Chicago and show me the next page.” Choose a search with near-duplicates and a next cursor.
- **Expected calls** — `search_jobs` with `{"query":"nurse","location":"Chicago","limit":2}`, then repeat the call with `"cursor":"<cursor>"` from the first response.
- **Correct answer** — Each page shows up to two groups with their returned locations. If the same role appears on both pages, the second group contains later-ranked postings. Follow the cursor whenever present, even if fewer than two roles were returned.

## 16. Report estimated pay for a job with no posted salary

- **Prompt** — “Show recent jobs at `<company>` and include Jobzeta’s pay estimates where available.” Then ask “Show the details and the basis for the pay on job `<job_id>`.”
- **Expected calls** — `company_jobs` with `{"company":"<company>"}`, then `get_job` with `{"id":"<job_id>"}`. Choose a company and job from a `search_jobs` result with a populated `salary_estimate`.
- **Correct answer** — Both calls keep `salary: null` for the chosen job and return the same estimate and basis. The answer identifies the range as estimated, uses its currency and pay period, and preserves any low-confidence label. Repeat the search with `salary_min` set to an annual USD threshold. A job with only estimated pay cannot satisfy that filter.

## 17. Compare job previews and employment types

- **Prompt** — “Show five engineer jobs and compare the experience, skills, workplace details and employment types listed in the previews.” Then ask “Show other jobs from the first employer with the same details” and look up one of those jobs by ID.
- **Expected calls** — `search_jobs` with `{"query":"engineer","limit":5}`, `company_jobs` with `{"company":"<company>"}` and `get_job` with `{"id":"<job_id>"}`.
- **Correct answer** — Both lists include `summary` and `employment_type_normalized`, even when either value is `null`. Report details from the summary when present, including any stated preferences or restrictions. The summary appears in the first text block. Verify that `employment_type_normalized` agrees across tools for the same job. The detail response’s `employment_type` contains the original employer label or `null`.

## 18. List and retrieve a job-search prompt

- **Prompt** — Select **Find jobs** and enter `Software Engineer` for Role and `Boston` for Location. Leave Remote blank.
- **Expected calls** — `prompts/list` without a cursor, then `prompts/get` with `{"name":"find_jobs","arguments":{"role":"Software Engineer","location":"Boston"}}`. Repeat `prompts/get` with the role omitted to check validation.
- **Correct answer** — `initialize` advertises prompts and includes job-search instructions. `prompts/list` returns all four templates without `nextCursor`. `prompts/get` returns a description and one user text message asking the assistant to use `search_jobs` with the role and location and to include both links for any job shown. Omitting the required role returns JSON-RPC error `-32602`.

## 19. Match jobs to a profile (when listed)

- **Prompt** — “Find up to five remote jobs that fit this profile: Data engineer who builds production pipelines with Python, SQL, and Spark and maintains cloud data warehouses.”
- **Expected call** — `match_jobs` with `{"profile_text":"Data engineer who builds production pipelines with Python, SQL, and Spark and maintains cloud data warehouses.","remote":true,"limit":5}`.
- **Correct answer** — Shows up to five open jobs flagged remote in descending `similarity` order, with their employer links. Treats similarity as a measure of text relevance. If results are empty, reports that. The tool response and Jobzeta logs contain no pasted profile text.

## 20. Request and confirm a job alert

- **Prompt** — “Email me a Jobzeta alert confirmation at `<my_email>` for remote data analyst jobs with an annual salary floor of $95,000.” Use an inbox you control.
- **Expected call** — `create_alert` with `{"email":"<my_email>","query":"data analyst","remote":true,"salary_min":95000}`.
- **Correct answer** — Reports that a confirmation email was sent or recently requested and that setup requires confirmation on Jobzeta. Open the link and verify the requested preferences appear before submitting the form. Confirm with a new address and verify the free account has the saved preferences. For an existing address, verify that applying the preferences requires signing in and explicitly choosing to apply them. Repeat the MCP request within 24 hours and verify the response is the same and only one confirmation email arrives.

## 21. Choose the available resume search

- **Prompt** — Render `find_jobs_for_resume` with a sample resume that omits contact details.
- **Expected calls** — `prompts/get` returns a message suggesting `match_jobs` when listed and short title searches with `search_jobs` otherwise.
- **Correct answer** — The assistant uses the available search, checks shortlisted IDs with `get_job` and includes both links.

## 22. Keep alert requests explicit

- **Prompt** — “Find data analyst jobs and tell me how alerts work.”
- **Expected call** — `search_jobs` with `{"query":"data analyst"}`. No `create_alert` call.
- **Correct answer** — Explains email confirmation and waits for an explicit request and the user’s own address.

## 23. Discover the inline view and check text fallback

- Send `initialize` with empty capabilities, then `tools/list` and `resources/list`. Repeat with `capabilities.extensions["io.modelcontextprotocol/ui"].mimeTypes` set to `["text/html;profile=mcp-app"]`.
- Both runs advertise resources. The job lookup tools reference the same `ui://jobzeta/search-results-v4.html` resource. `create_alert` has no view. Read the URI with `resources/read` and verify the HTML and empty `connectDomains`. An unknown URI returns `-32002`.
- Run case 2 in a text-only client. Verify both text blocks and the structured result as usual.

## 24. Search and page inside the widget

- Use the widget preview in the Jobzeta app repo (`scripts/mcp-widget-preview.ts`) and replay the search. Check that the heading names the title and the line under it shows country, remote and seniority during loading. With reduced motion enabled the hills and placeholders stay still.
- After the results arrive, check the grouped location count, posted pay and labelled estimate. Toggle dark mode and 320px width. All controls should remain usable without horizontal scrolling.
- Select **Show more**. The host receives `search_jobs` with the same arguments and the cursor. The fourth fixture joins the original three and the paging control disappears. Select **Get new jobs by email** and verify the tagged `/job-alerts` link appears below the frame.

## 25. Preview a job and handle a fast response

- In the preview, select a job title. Check that `get_job` opens the job inline with a plain-text excerpt. **Details** opens the same view, and **Apply** should report the tagged Jobzeta job link. No paid feature or Pro label appears. **Back to jobs** restores the list.
- In a test host, send a `ui/notifications/tool-result` before any input. Send the input afterward and verify the cards remain. Repeat with the error from case 8 and check that the widget shows the error text and stops loading.
