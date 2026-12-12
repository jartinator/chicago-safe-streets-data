---
status: sent
initiative: foia
to: cdotfoia@cityofchicago.org (or GovQA portal: chicago.gov/publicrecords → Transportation)
subject: FOIA request — CDOT bicycle count data
drafted: 2026-07-13
sent: 2026-07-26
tracking: S146898-072726 (CDOT) — acknowledged 2026-07-27, +5 extension taken same day, response due 2026-08-10
tracker: #33
---

> **Sent 2026-07-26** from the project address, as the project. Recorded here
> 2026-07-29 during a mailbox reconciliation — the letter went out three days
> earlier and this file still said `ready`.
>
> CDOT's extension notice checked two boxes: *records not located in the course
> of routine search* and *consultation needed*. The first one is the interesting
> one. It suggests the 2009 count study data (item 1) is not sitting anywhere
> obvious, which is consistent with it being 17 years old and predating any
> current records system. A "no responsive records" answer on item 1 is a real
> possibility; items 2–5 are the ones to watch.

# FOIA request: CDOT bicycle count data

**How to submit** (same channels as the mileage-history request):
- Online portal (GovQA): https://www.chicago.gov/publicrecords → Department
  of Transportation — auto-assigns a tracking number, and the city says
  online submissions reach staff fastest; or
- Email the body below to **cdotfoia@cityofchicago.org** (listed on
  https://www.chicago.gov/city/en/depts/cdot/supp_info/cdot_foia.html).

Statutory response: 5 business days, extendable +5. Note: Chicago publishes
all FOIA requests (requester name + request text) in its public FOIA log.
Log the filing in `docs/foia/log.md` with date and tracking number.

*Verification status (2026-07-13): all anchors checked — see the checklist
at the bottom. Item 5 was rewritten after the check: the Cycling Strategy
PDF contains only infrastructure-growth (mileage) claims, no trips claim,
so item 5 now asks broadly for whatever ridership/trip data CDOT relied on
in 2023.*

---

To: FOIA Officer, Chicago Department of Transportation

Re: Freedom of Information Act request — bicycle count data

Dear FOIA Officer,

Under the Illinois Freedom of Information Act, 5 ILCS 140, I request copies
of the following. Each item is independent — a partial response is welcome,
and for any dataset an export of the existing spreadsheet or database in its
native format is preferable to any newly created document.

1. The bicycle count data underlying CDOT's February 25, 2011 news release
   "CDOT Bicycle Count Study" — the location-level counts from the automated
   pneumatic tube counters deployed at 26 locations citywide in summer/fall
   2009, in the form maintained.

2. Any subsequent CDOT bicycle count data from 2010 to the present,
   including manual or volunteer counts (for example, the spring 2015
   weekday counts at Chicago Avenue & Wells Street referenced in public
   reporting) and any automated counts, in the form maintained.

3. Records of bicycle count data received by CDOT from the permanent
   counter at Chicago Avenue & Wells Street (installed December 2022 in
   coordination with the adjacent development), and any agreement governing
   that counter's data. We note the counter's public Eco-Counter display
   page (https://eco-display-map.eco-counter.com/site/300037197) last
   published data on February 17, 2026; we additionally request any records
   concerning the interruption or discontinuation of that public data feed.

4. The agreement and deliverables for the CDOT-sponsored Replica / Sam
   Schwartz analysis of Chicago bicycling trends released in May 2024
   ("Measuring Chicago's Boost in Biking"), including any underlying
   summary tables by neighborhood or trip purpose.

5. Any data, analyses, or records relied on by CDOT in 2023 to characterize
   growth in bicycle ridership or bicycle trips in Chicago (as distinct
   from growth in bikeway mileage), including any preliminary modeled-
   volume analyses predating the May 2024 Replica report.

I request a waiver of fees under 5 ILCS 140/6: this request is made for
noncommercial purposes in connection with an open-source, publicly
available civic project ("On Your Left!") that publishes Chicago bike-safety
data for public benefit, and disclosure serves the public interest.

Separately from this request: if bicycle count data is something CDOT would
consider publishing on the City's data portal on an ongoing basis (as New
York City and Washington, DC do for their bicycle counters), we would
enthusiastically use and publicize it, and we are happy to share a short
note on dataset structures that have worked well in other cities — offered
as a resource, not a prescription. A recurring portal dataset would also
spare your office future one-off requests like this one.

Electronic delivery to the email below is preferred.

Sincerely,
On Your Left! — an open-source Chicago bike-safety data project
onyourleftopensource@gmail.com
https://jartinator.github.io/on-your-left/

---

## Verification checklist — COMPLETED 2026-07-13

Full citation list: `cdot-counter-crawl.md`.

- [x] **2011 release exists & says what we cite** (item 1):
  https://www.chicago.gov/city/en/depts/cdot/provdrs/bike/news/2011/feb/cdot_bicycle_countstudy.html
  — confirm: 26 locations, 2009, tube counters, Ben Gomberg.
- [x] **2022 counter story** (items 2–3):
  https://chi.streetsblog.org/2022/12/16/the-wait-is-over-chicago-now-now-has-a-bike-counter-at-chicago-wells-in-river-north
  — confirm AMLI funding detail and the 543-rider 2015 count reference.
- [x] **Eco-Counter public display map** — CHECKED 2026-07-13: the
  Chicago/Wells counter is listed (site 300037197) but its feed shows
  "last published data 2/17/2026" and exposes no historical data — the
  public page is a dead end, which strengthens item 3 (cites the feed
  interruption).
- [x] **Replica analysis** (item 4):
  https://www.replicahq.com/post/measuring-chicagos-boost-in-biking and
  https://chicago.suntimes.com/transportation/2024/05/09/bicycle-chicago-safety-transportation-city-hall-roads-environment-commute-health
  — confirm "sponsored by the city transportation department" phrasing.
- [x] **Cycling Strategy trip-doubling stat** (item 5): CHECKED — the PDF
  contains only infrastructure-mileage growth claims ("bicycle
  infrastructure has more than doubled since 2010"; network 193.2 mi 2014 →
  423.4 mi 2022 with low-stress split), NOT a trips claim. Item 5 rewritten
  to the broader ridership-records form above. Bonus finds recorded in
  `cdot-counter-crawl.md`: CDOT's official historical mileage table, and a
  CDOT "bikeway density per community area" metric matching our coverage
  metric.
- [ ] **Prior-request precedent** (optional — sharpens, doesn't gate):
  search the FOIA Request Log – Transportation for "bicycle"/"bike count"/
  "counter" — queries in `https://github.com/jartinator/chicago-safe-streets-data/blob/3062d3b6120466c5616074a99f238342af5841a9/docs/research/followups/local-pull-runbook.md` §3.
- [x] **Submission channel**: cdotfoia@cityofchicago.org or the GovQA
  portal (chicago.gov/publicrecords) — see header.
