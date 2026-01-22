# Mission

## Objective
Create a Python module that fetches a given URL using a Google crawler user-agent and saves the **raw HTML response** to a `.html` file.
The output must reflect **exactly what is returned at HTTP fetch time**, without JavaScript execution or content modification.

## Context
Many modern websites rely entirely on client-side rendering (CSR). When fetched via a normal HTTP request, these pages often return an HTML shell with no meaningful content. This is exactly what search engine crawlers initially receive.

Before building SEO audit logic, prerendering, or analysis layers, we need a **reliable and honest fetcher** that captures what Google sees during the fetch phase.

This module is the foundation for later SEO audits, diffing, and prerender workflows.

## Requirements
- [ ] Accept a URL as input
- [ ] Fetch the URL using HTTP GET
- [ ] Emulate a Google crawler via User-Agent
- [ ] Support the following Google profiles:
  - [ ] Googlebot (desktop) – default
  - [ ] Googlebot (smartphone)
  - [ ] Google-InspectionTool
  - [ ] Google-Extended
- [ ] Follow HTTP redirects
- [ ] Capture the final HTTP response body
- [ ] Decode the response body using the declared encoding (fallback to UTF-8)
- [ ] Write the response body to a `.html` file
- [ ] Generate a deterministic, filesystem-safe filename derived from the URL
- [ ] Return the path to the generated file
- [ ] Raise clear errors for network failures or invalid profiles

## Constraints
- No JavaScript execution
- No headless browsers
- No prerender services
- No DOM manipulation
- No HTML normalization or prettifying
- No SEO analysis or audit flags in v0
- Use a synchronous HTTP client (`requests`)
- No cookies, sessions, or persistent state

## Success Criteria
- Given any URL, the module produces a `.html` file whose contents match the raw HTTP response body
- The output matches what `curl` would retrieve using the same User-Agent
- Client-side rendered pages result in HTML shells, not rendered content
- Different Google profiles can be selected and verified via headers
- The module behaves deterministically across runs

## Files to Focus On
- `fetcher.py` – HTTP request logic
- `profiles.py` – Google crawler user-agent definitions
- `io.py` (or equivalent) – filename generation and file writing
- `__init__.py` – public API surface

## Out of Scope
- SEO audit flags
- Content analysis
- JavaScript rendering
- Headless browser integration
- prerender.io or similar services
- CLI interface (library-first for v0)
- Diffing or comparison logic
- Metadata or JSON sidecar files

## Additional Context
- The module must replicate the behavior observed via terminal tools such as `curl`
- “Pre-rendered content” refers strictly to **HTML available at fetch time**
- Pages that return empty or JS-only shells are valid and expected outputs
- This project is intentionally minimal to serve as a reliable base for future waves

---
*Tips for effective missions:*
- *Be specific: "Add logout button to navbar" > "improve auth"*
- *Provide examples of desired output when possible*
- *Mention edge cases you're aware of*
- *Reference existing patterns in the codebase*
