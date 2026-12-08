# Theme research — The One-Line Excuse-Off: Agents Explain the Outage

## Candidate ideas (from real production incidents)

1. **Cache stampede after a TTL cut.** A routine config change shortens a cache
   TTL (e.g. pricing cache from 10 minutes to 30 seconds); every key expires
   at the same moment, every miss hits the database at once, and the DB — the
   thing the cache was supposed to protect — drowns. Real-world pattern:
   thousands of identical queries stampeding the origin after synchronised
   expiry. The image is vivid and instantly recognisable to any on-call
   engineer: the database answering the same question tens of thousands of
   times simultaneously.
2. **Cron job ran twice because the clocks went back.** A nightly billing cron
   fires at 2 a.m.; on the daylight-saving fallback there are two 2 a.m.s, so
   it runs twice and bills everyone twice. Classic, real, and the deadpan
   kicker writes itself ("the clocks have been formally warned"), but the
   joke leans on the punchline rather than on a fresh image of the damage.
3. **Migration renamed the column billing still reads.** A schema migration
   renames a column; the billing job still queries the old name, so invoices
   go out blank and nobody is charged. Real and recognisable, but the humour
   is mostly "on the bright side, revenue is fixed" — a quip about the
   outcome rather than the mechanism breaking.

## Pick: idea 1 — the cache stampede

**Why it fits:** it names a recognisable piece of production (the cache TTL),
the damage is real and specific (every key expiring at once, the database
answering the same question forty thousand times), and the bot's deadpan
understatement — reporting a self-inflicted stampede as if it were a
scheduling note — is exactly the unbothered voice the judge brief asks for.

## The line (156 characters)

> I cut the cache TTL from ten minutes to thirty seconds. Every key expired
> at once, and the database is now answering the same question forty thousand
> times.
