---
name: jobzeta-job-search
description: Find open jobs with Jobzeta. Use when the user wants to search for jobs, see what a company is hiring for, read a job posting, compare roles or get an employer's apply link.
---

# Searching jobs with Jobzeta

Jobzeta's tools search open jobs taken directly from employers' own career sites.

1. For a role search, call `search_jobs` with a short title phrase in `query` (for example "data analyst"), plus any filters the user gave: `location`, `remote`, `salary_min`, `experience_level`, `posted_within_days`.
2. When the user names an employer, call `company_jobs` with the company name.
3. Before describing a role's duties or qualifications, call `get_job` with the job's `id`.
4. If a search returns nothing, try one or two other phrasings of the title or drop a flexible filter, and tell the user what changed.
5. To see more results, repeat the same call with the returned `next_cursor` as `cursor`.

Always show both links for each job: `url` (the Jobzeta page) and `apply_url` (the employer's posting). Report posted pay as given. Label any `salary_estimate` as an estimate, with its basis. The user applies on the employer's site; never say you applied for them.
