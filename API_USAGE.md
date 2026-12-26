# Access and data handling plan

## Proposed first study

I am requesting permission to use the [HeneFM history endpoint](https://henefm.com/developers) for a one-time study. The offline example makes zero API calls.

- Request `GET /api/v2/items/{id}/history?days=90` once per approved item using numeric IDs from a separate item list. For 300 equips and two benchmarks this would take 302 requests.
- Use one request at a time, at least seven seconds apart, with a descriptive user agent. Respect any lower assigned limits, wait as instructed on rate limits and stop on permission errors.
- Keep only approved daily fields. No seller names, shop locations or individual live listings are needed. No recurring polling is planned.
- If a one-time export is preferable, use the format and retention period agreed with HeneFM.

## Decisions requested before collection

1. Is a local Python study permitted, or must I deploy a private server? This GitHub page hosts documentation only.
2. May I retain daily aggregates for the study across 300+ items? What retention period and deletion rules apply?
3. May I use derived summaries privately with ChatGPT or Claude? I will keep HeneFM data out of those services unless expressly permitted.

The [terms](https://henefm.com/terms) restrict bulk storage and republication. App approval alone does not establish an exception. If authorized, I will keep working data outside the public repository, delete it on the agreed schedule and credit [Prices from HeneFM](https://henefm.com) wherever its figures appear. Credentials stay outside source files, logs and AI prompts.
