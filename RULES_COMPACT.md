# BR QA — Compact Rules Reference

## NEVER-FLAG LIST
- Timezone labels (CET/CEST/UKT/BST/EST/EDT/JST/HKT) — never check, never flag in any direction
- **Times must be 24-hour format** — `11.30` not `11.30am`; `23.30` not `11.30pm`. Flag `am`/`pm` suffixes on any time in the body as wrong.
- ESG short/long form in headline (Grn↔Green, Soc↔Social, Sus↔Sustainable) — interchangeable
- `(equiv. MS+X)` / `SOFR equivalent` in body — optional, never flag presence or absence
- `may follow, subject to market conditions` in mandate body — preferred but NEVER required; NEVER flag its absence
- **`bookOrRating` with exactly 3 BRs — NEVER FLAG regardless of whether JT-LEADS or bank names are used; both are correct at 3 banks; only flag at ≤2 BRs (must use bank names)**
- WNG marker missing from headline — optional
- Level embed missing at Book Update or Allocations headline — optional
- `(Excl. JLMs)` qualifier missing from body — optional (but `(Incl. Xm JLM)` with figure IS required)
- Hedge reference bond / hedge ratio in body — source-only, never flag missing
- Term loan / ABL cross-reference amounts in proceeds description — NEVER flag as stale when source says "term loan revised to $X". The proceeds description reflects the original capital structure at deal launch; term loan revisions (often made alongside a bond downsizing) do not require updating the proceeds cross-reference in the body.
- `Books subject [time] / [time]` — hedge/books deadline timing line; goes at end of body paragraph as plain text; never flag its presence, absence or format AS STANDALONE TEXT; BUT if it appears after a `Book update:` prefix with no actual book figure (e.g. `Book update: Books subject at 12.50 UKT/13.50 CET.` with no size), that IS wrong — flag: `Book update:` section must contain a book size, not just a timing line
- Tax-changes call / withholding-tax / tax-deductibility — NEVER flag in any direction. "Tax changes call." is a valid structural feature on SNP bonds and other bond types — do NOT flag it as stray text or suggest removing it. NEVER flag "Rating Event / Tax Deductibility Event call at 101" in hybrid body either — both are standard structural provisions. SEB GBP 6y SNP 14790436 (2026-12-01).
- `SNP` in headline on Canadian bail-inable — **SNP is correct**; NEVER flag SNP → bail-inable for Canadian bail-inable bonds; `seniorNonPreferred=true` on priced-form
- `ggb` on priced-form — never propose `ggb=true`; only propose `ggb=false` if currently true
- `nonBullet=Y` — never propose; valid values are NC codes (`16NC6`) or `N`
- `FXD` suffix on structure — BR never uses it
- `144A/RegS` / `SEC` / `RegS` / `TEFRA D` / `NGN` in headline — docs-format markers live in body only
- Scope/DBRS/KBRA/JCR/R&I/ARC ratings missing — BR only carries M/S/F
- Sale-into-Canada / Clearing lines missing — never flag
- Stage-word casing (`Final terms`/`Final Terms`, `Book update`/`book update`) — flexible, never flag
- `Rev Guidance` in headline — acceptable abbreviation for `Revised Guidance`; NEVER flag as wrong or require the full form
- `IPG` in headline — acceptable abbreviation for `Initial Price Guidance` / `Initial Guidance`; NEVER flag as wrong or require the full form (Bloomberg blasts use IPG); body opener `Initial guidance is X% area for...` is equally valid — NEVER rewrite to `IPTs are...`
- `SARON MS+` in body/headline on CHF deals — correct, do NOT drop the MS
- Tranche form `timing: "launched"` at Allocations Out — correct carry-forward
- `priceEvolution` at Launched may stay at guidance level — don't flag pe=guidance vs body=launched-spread
- SOFR equiv + timing="DROPPED" on dropped FRN tranche — valid format
- Slash placeholders in body rating text (e.g. `/BBB/ (S&P)`, `Baa3//` ) — NEVER flag; slashes show M/S/F position and single-agency ratings may retain them in body text
- Multi-tranche headline missing per-tranche tenors — `dual-tranche` marker sufficient
- SSN / Senior Secured is NOT a headline format flag
- 144A/RegS is NOT a headline format flag — never add to headline
- HoldCo is NOT a headline format flag
- `(the #)` / `(the number)` — body only, NEVER headline
- Issuer name shortening in headlines (dropped SCF/AG/N.V.) — intentional for char limit
- Quotation marks wrapping mandate body — correct (direct bank quote)
- `equivalent`/`equiv.` in body — optional
- No joined levels in multi-tranche headlines
- BR `type` field (EXPECTED/PRICED) — internal workflow state, not deal stage
- Structure field truncation (9-char cap, e.g. `11.5NC10` for `11.5NC10.5`) — by design; when structure includes a format flag (e.g. `Grn`), dropping decimals to fit within 9 chars is valid (e.g. `10NC5 Grn` = 9 chars is correct for `10.5NC5.5 Grn` = 13 chars); NEVER flag truncation when the stored value is ≤9 chars; NEVER suggest a fix that itself exceeds 9 chars — always count characters of the proposed value before flagging
- `(no books)` bank drops entirely from body and banks.active/passive
- Tenders/LM/buyback/exchange/consent solicitation — verdict:"skipped", no post
- **Co-managers and Senior Co-Managers — NEVER in banks.active OR banks.passive; excluded from both arrays entirely** — NEVER flag their absence from passive; NEVER suggest adding them to passive; they may appear in source/body text but are excluded from BR bank arrays by design. This applies to all co-manager labels: Co-Manager, Senior Co-Manager, Co-Lead Manager, JLNB.
- `JLNB` (Joint Lead Non-Books) — NOT in banks.active OR banks.passive; excluded same as co-managers
- "X to B&D" — role designation among existing JBRs, never changes bank counts
- MC/PC in additionalInfo — only flag if source explicitly states collateral type
- `Books last heard:` colon-form vs `Books last heard over` in additionalInfo — both acceptable
- additionalInfo book figure lagging by one stage — acceptable
- Book Update headline without embedded `at <level>` — acceptable (char limit); when level IS included, it goes BEFORE the colon: `… at <level>: Book update` (same as Final Terms/Allocations out); NEVER flag `at <level>: Book update` as wrong
- `Final Terms is …` as body opener — WRONG, never quote as a Fix
- **`Spread set at…` vs `Yield set at…` at Final Terms / Priced — CRITICAL**: `Spread set at MS+78bp` is correct when the level is a benchmark spread. `Yield set at 5.825%` is correct when the level is a yield/coupon percentage. Using `Spread set at 5.825%` when 5.825% is a yield is WRONG — flag it and fix to `Yield set at 5.825%`. The distinguishing test: if the level contains a `%` with no benchmark prefix (MS+, T+, UKT+, E+, SONIA+, etc.), it is a yield, not a spread. **When fixing `spread` → use `yield` (not `coupon`) — e.g. "spread already set at 3.20%" → "yield already set at 3.20%".**
- `Size set at…` / `<X> set at…` as body opener at Final Terms stage — acceptable forms; do NOT flag as stage mismatch; Final Terms body opener is flexible
- Minor wording: "Original mandate as follows:" vs "Original mandate is as follows: -" — don't flag
- Don't flag punctuation nits on established shorthand (excl JLM, incl JLM, T+X)
- Fxd-to-Frn coupon structure / regulatory boilerplate — never flag missing
- SMR / List / Law when source didn't provide them — never flag
- Missing benchmark ref (UKT/UST/DBR/OAT) — pricing-stage only; added when a spread is set relative to it. Never flag at IPTs/Guidance/Launched (benchmark comes at pricing)
- FRN priceEvolution drops tenor prefix (`E+55a` not `3mE+55a`)
- Spread `a` shorthand (e.g. `MS+100a`) — valid ONLY in `priceEvolution` fields; NEVER in the headline or body. Headline and body must use full form `MS+100bp area`. Flag `MS+100a` in headline as wrong.
- CITIC Securities + China CITIC Bank Intl = one BR bank ID; don't flag 1-gap
- BOCOM / Bank of Communications / BOCOM International = same BR bank ID; source may list "Bank of Communications" and "BOCOM International" as separate entries — count as 1, don't flag the gap
- `WFS` and `WFC` are both acceptable abbreviations for Wells Fargo Securities — NEVER flag either as wrong; treat as interchangeable
- priceEvolution one-digit truncation when full value exceeds ~14 char field limit — by design
- Tranche `volume` field character limit — if the source size (e.g. CNY2.024bn, USD1.458bn) doesn't fit and the associate has entered a rounded/truncated value (e.g. 2.02bn, 1.45bn), do NOT flag the rounding as a mismatch. **NEVER suggest a fix value that itself doesn't fit in the field** — always verify the suggested value fits before flagging; if `1.45bn` is stored and `1.458bn` doesn't fit, `1.45bn` is correct.
- 1-year par call NOT in additionalInfo — only sub-year atypical windows (2mo/3mo/6mo)
- 0.1% rounding in statsCategories to reach 100.0 — not a defect

## HEADLINE RULES
- Must start with `**` prefix on EVERY update, no exceptions — not stage-based, not day-based. **ALWAYS flag if `**` is missing**, regardless of whether the deal is pre-priced or Priced, and regardless of which calendar day the update lands on.
- Elements: `** <Issuer> <CCY><Size> [qualifier] <Tenor/Structure> [format flags]: <Stage> <level>` — level comes AFTER the stage word for ALL stages EXCEPT Final Terms, Allocations out, and Book Update
- **`bmk` / `benchmark` in the headline MUST be replaced with the actual size once the deal has sized.** `bmk` is only acceptable at IPTs / Guidance / Book Update when the size is not yet set. At Launched, Final Terms, Priced, and Allocations: if source shows a specific size (e.g. EUR500m), `bmk` in the headline is WRONG — flag it and give the specific size as the fix. Same rule applies to the tranche form `volume` field.
- Level BEFORE colon for: `Final Terms`, `Allocations out`, `Book Update`, and `Size update` — e.g. `** EUR750m 6.5y at MS+78bp: Allocations out`; `** USD750m 5y at T+195bp: Final Terms`; `** BPCE EUR bmk 6NC5 SNP at MS+140bp area: Book update`; `** Republic of Finland CHF125m 10-year at SARON MS+23bp: Size update`
- Level is OPTIONAL at Book Update (acceptable to omit if no space): `** BPCE EUR bmk 6NC5 SNP: Book update` is also correct
- NEVER flag `** <Issuer> … at <level>: Book update` as misplaced — level before colon is correct for Book Update
- NEVER flag `** <Issuer> … at <level>: Size update` as misplaced — level before colon is correct for Size update (same rule as Book Update)
- NEVER flag `**: IPTs T+120bp area` or `**: Guidance T+100bp` or `**: Launched at T+110bp` as wrong placement — these are all correct (level after stage word)
- NEVER flag `** at <level>: Allocations out` as misplaced — level before colon is correct for Allocations out
- `Allocations` and `Allocations out` are BOTH acceptable stage words in the headline — NEVER flag `Allocations` as incomplete or require `Allocations out`
- Format flags in headline: Grn, Soc, Sus, EuGB, CB, MC, T2, AT1, Sub, Sukuk, Kangaroo, Samurai, tap, add-on
- NOT headline flags: 144A/RegS, SSN/Senior Secured, HoldCo, `(the #)`
- Stage word must match body opener
- **Bloomberg source headline labels DO NOT determine the BR stage.** Bloomberg uses its own terminology (e.g. "Update #2 / Final Terms", "BOOKBUILD UPDATE", "FINAL TERMS UPDATE") which does NOT map 1:1 to BR stage words. Determine the correct BR stage from the UPDATE CONTENT: if the source update contains a books figure (books closed / books over / books in excess of X), the correct BR stage is `Book update` — NOT `Final Terms` just because Bloomberg calls it "Final Terms" in their header. A "Book update" may follow a prior "Final Terms" update when books close after pricing is set.
- **EXCEPTION — named pricing stages take priority over content-based Book update inference.** When the source explicitly names `FPG` (Final Price Guidance), `Guidance`, `Revised Guidance`, `Spread set`, or `Launched`/`Final Terms` as the stage, that named stage is correct even if the body also contains a books-over figure. A books figure appearing alongside FPG/Guidance is normal (books are often referenced in the same update as guidance). NEVER override a named source stage to `Book update` just because a books figure is present.
- Level matches body + source (single-tranche only; multi-tranche = no level in headline)
- Multi-tranche: `dual-tranche` for 2, `multi-tranche` for 3+; no per-tranche tenors
- Size qualifiers: `(exp.)` for expected, `+` or `(min.)` for minimum, `(max.)` for maximum — placed after size, before tenor
- **Multi-tranche: when source explicitly states an aggregate deal size (e.g. "Max deal size EUR 9bn", "Total deal size USD 5bn", "Aggregate size GBP 2bn"), that stated figure takes precedence over any computed sum of individual tranche expected sizes for the headline.** The qualifier must match: "Max deal size" → `(max.)`; "Min deal size" → `(min.)`; stated without qualifier → firm size (no tag). Flag if the headline uses a computed per-tranche sum instead of the stated aggregate. Example: source has six tranches exp. €1.75bn/€1bn/€1bn/€1.5bn/€1.5bn/€1.5bn (sum=€8.25bn) AND states "Max deal size EUR 9bn" → headline must be EUR9bn (max.), not EUR8.25bn (exp.).
- Launched/Final Terms: "Launched" and "Final Terms" are interchangeable stage words for the same deal stage — NEVER force one over the other because Bloomberg source says "FINAL TERMS" or "LAUNCHED". Valid headline forms: (A) `… at <level>: Final Terms` (level BEFORE colon, Final Terms stage word); (B) `… <tenor>: Launched at <level>` (level AFTER stage word, Launched stage word); (C) `… dual-tranche: Launched` (multi-tranche, no level). Body opener matches: (A) direct summary / `Yield set at…` / `Spread set at…` (no stage prefix); (B) + (C) `Launched: Size set at…`. NEVER `… at <level>: Launched` (level before colon is wrong for Launched form — level must come AFTER the stage word).
- `Revised guidance` when level moves between guidance updates (not `Guidance` or `Book update`)
- Stage progression: Mandate → IPTs → Price talk → Guidance → Revised Guidance → Book Update → Spread set → Launched/Final Terms → Allocations → Priced → Book stats (post-pricing allocation stats)
- **Book stats headline** — when a Bloomberg BOOKSTATS message arrives, the BR headline MUST be updated to `** <Issuer> <CCY><Size> <tenor> at <level>: Book stats` (level before colon, same as Book Update/Allocations out). If the headline still shows a prior stage (e.g. `Priced`) when the Book Stats source has arrived, flag it. Example: `** Slovak Republic EUR2.5bn 10Y at MS+77bp: Book stats`. Level is the final pricing level (same as Priced headline level).
- `Spread set` is a valid BR stage — spread fixed but deal not yet formally priced; do NOT flag as wrong stage or require priced-deal record
- **`Spread set` source + both size AND spread confirmed → BR stage is `Final Terms`, NOT `Spread set`.** When the source update labels itself "Spread set" but the update confirms BOTH a firm size AND a firm spread/level, the correct BR stage is `Final Terms` (not `Spread set`). A source label of "Spread set" only means the stage is `Spread set` in BR when size is still unconfirmed (benchmark/WNG/no-grow range). If size is already pre-set/firm AND spread is now set in the same update, treat it as `Final Terms`. NEVER flag a `Final Terms` headline as wrong just because the Bloomberg source header says "Spread set" when both size and spread are confirmed.
- `Upsized` and `Size update` are valid BR stage words — used when source announces a change in deal size (e.g. benchmark → firm minimum); NEVER flag as non-standard; level goes BEFORE the colon (same rule as Book Update)
- `Price talk` is a valid BR stage word — used when source says "PRICE TALK" after a prior IPTs stage (narrowed range before final guidance); body opener: `Price talk is X% for <Issuer>'s...`
- NEVER upgrade source "Price Talk" to "Guidance" in the flag — if source says "Price Talk", the BR stage Price Talk is CORRECT; only flag as wrong stage if source explicitly says "Guidance"
- When source updates BOTH size and level at Price Talk (e.g. size upsized + spread range revised), headline must reflect both changes: `** <Issuer> <new size> <tenor>: Price Talk <new range>` — flag if either size or level is stale
- `Revised IPTs` is almost never correct — source "PRICE TALK" after IPTs = `Price talk`, not `Revised IPTs`
- `Revised Guidance` only when level explicitly moves AFTER a Guidance stage was already published
- HY NC structure must appear in headline (`5NC2` not just `5y`)
- `dual-tranche` / `multi-tranche` after tenor: `EUR500m 5y dual-tranche`

## BODY RULES
- Opener format: `<Stage phrase> is <level> for <Borrower>'s <size> <structure> <ranking> <Notes/Bonds>, due <maturity>.`
- Priced opener: `Priced: <size>, coupon <X>%, due <date>.`
- Multi-tranche opens `Tranche A:` + `Tranche B:` + `Common terms:` — never `Launched:` opener
- **Multi-tranche body must go DIRECTLY to `Tranche A:` — NO introductory overview paragraph before the tranche breakdown.** If the body opens with a summary sentence (e.g. "IPTs are X area for the [tenor] and Y area for the [tenor]...") before `Tranche A:`, flag it. The per-tranche levels belong inside each `Tranche A:` / `Tranche B:` block, not in a preamble.
- Allocations out body opener — there is NO required prefix; NEVER flag body opener at Allocations / Allocations out stage; the body is free-form (e.g. "Allocations out now. Size set at…" with no stage-prefix rule)
- Check `Common terms:` count == 1 on multi-tranche (duplicated = defect)
- Body strips accents/diacritics — flag if accents remain (except at Mandated stage)
- Benchmark date format: spell out month + year (`OBL 2.1% April 2029`, not `04/29`)
- House-style ordering: MWC before par call
- ISIN only in body — never CUSIP
- ISIN placement at Priced: single-tranche = end of closing paragraph; dual/multi-tranche = end of each tranche line; ALWAYS flag if ISIN is missing from body at Priced stage
- Spread range from source must be preserved in full (not just one endpoint)
- `area` is redundant after a range — `8.75/9.25%` and `MS+130/135bp` already imply area; flag body opener `X/Y% area` → `X/Y%` (same rule as priceEvolution field where `a` suffix is never added to ranges)
- Per-tranche fields that differ go per-tranche, not in Common Terms
- **MWC placement on mixed fixed/FRN deals** — MWC does NOT apply to FRN tranches (make-whole calls are treasury-spread based; not meaningful for floating rate). Therefore on a deal with BOTH fixed and FRN tranches, MWC must NOT appear in `Common terms:` (which covers all tranches); it must appear in EACH fixed-rate tranche's own section. Flag if MWC is in Common Terms on a mixed fixed/FRN deal, and flag if MWC is missing from individual fixed-rate tranche sections. The FRN tranche correctly has no MWC. Deal 14771176 (2026-11-19): bot missed MWC absent from individual fixed-rate tranche sections on a 6-tranche deal with FRN.
- CHF/SARON body/headline: `SARON MS+X` (with MS); bare `SARON+X` is a defect
- **Mandate body mode is determined by SOURCE FORMAT — mismatching mode is a defect:**
  - **Mode A — direct mandate (prose source)**: source is a formal prose announcement (sentences like "has mandated X, Y, Z to organize…", "is expected to follow, subject to market conditions"); typically arrives with a €€€/★★★/$$$ header from the bank itself. → BR body must quote the mandate text **verbatim** in `"…"`. Two distinct defects to flag: (1) body uses `<Issuer> is planning…` (Mode B paraphrase) when source is prose — flag wrong mode; (2) body has the mandate text but is **NOT wrapped in `"…"` quotation marks** — flag missing quotes. Both are wrong; check for each independently. **CRITICAL: only flag missing quotes when you are CERTAIN the source is Mode A prose. If there is ANY sign the source is Bloomberg format (see Mode B signals below), do NOT flag missing quotes — it's Mode B, no quotes expected.** When in doubt, do not flag. Steris Irish FinCo 14741595 (2026-11-06): bot wrongly flagged missing quotes on a Bloomberg-sourced mandate (Mode B) — false positive.
  - **Mode B — Bloomberg/term-sheet source**: source is Bloomberg terminal format ("NEW DEAL: Issuer $Bmark…" with `•` bullet lines) or an IB-chat term-sheet with tabular/bullet fields. → BR body uses `<Issuer> is planning a …` paraphrase. Using verbatim quotes (Mode A) when source is Bloomberg bullets is WRONG — flag it.
  - **Key distinguishing signals**: Bloomberg source always starts "NEW DEAL:" / "PRICED:" / "GUIDANCE:" etc. and has `•` bullet lines. A direct mandate has prose paragraphs and often a formal "has mandated … to organize/arrange" sentence. When in doubt: prose paragraphs = Mode A; bullets = Mode B.
- **Mode A quoted mandate — no hard line breaks inside the quote.** When the body contains a verbatim quoted mandate (`"…"`), the quoted text must be a single continuous paragraph with no mid-sentence line breaks. If the quote contains a newline where the preceding line does NOT end with `.`, `!`, `?`, or `;`, that is a spurious hard wrap introduced by copy-paste from a fixed-width email or document. Flag it: `body — quoted mandate text has hard line breaks (mid-sentence line wraps); join into a single continuous paragraph`. Do NOT flag: (1) a newline after a sentence-ending `.` / `!` / `?` / `;` — those are intentional paragraph or clause breaks; (2) a genuinely separate second paragraph (e.g. "FCA/ICMA stabilisation applies." on its own line after a `.`). Only applies at Mandate stage. Never flag Mode B bodies (`is planning…` — no quote to check).
- **Roadshow Update / Timing Update body format** — two parts: (1) update content as a **prose paragraph** (source bullets joined with `. `, no bullet formatting); (2) `Original mandate is as follows:` on a new line; (3) the full original mandate body in quotes below. Flag if: bullets not joined to prose, `Original mandate is as follows:` line missing, or original mandate body absent.
- Both modes require: mandate verb + banks + role, ratings (both issuer + expected issue when different), UOP, logistics coordinator, rep/contact name (e.g. `Max Querling (Head of Financial Planning & Analysis)`) — flag if missing
- €€€/★★★ header line in mandate body — optional; NEVER flag its absence or corruption; body may start directly with issuer name/description
- `may follow, subject to market conditions` — preferred but NEVER required; NEVER flag its absence from the mandate body
- **`Book update:` is ONLY for genuine investor demand figures** (e.g. `Book update: Books over EUR1.2bn. Books open, today's business.`) — must be on its own new line; timing goes AFTER the figure on the same `Book update:` line. `Book update:` is WRONG if the line contains only: deal/bond sizing ("Size set at CHF115m"), timing only, or "Books open" with no demand figure — these go inline at the end of the body paragraph with no `Book update:` prefix. The ONLY exception for genuine demand figures is Priced stage where the book figure is appended inline to the closing paragraph with no prefix.
- Book-line at Allocations: own line with `Book update:` prefix; three cases for wording:
  1. **Allocations source explicitly gives a (new) final books figure** → `Final books over X` (most authoritative; figure may differ from books-closed)
  2. **Allocations source is SILENT AND prior stage said "books closed / orderbooks closed" with figure X** → `Final books over X` is valid — treat the books-closed figure as final. Do NOT flag `Final books` just because the Allocations source is silent (IDA EUR1bn 14700694: Launched said "Orderbooks closed over EUR1.2bn" → `Final books over EUR1.2bn` at Allocations = CORRECT)
  3. **Allocations source is SILENT AND prior stage only had a mid-book figure (no "books closed" language)** → `Books last heard over X` — do NOT use `Final books` here
  - NEVER flag `Final books` wording at Allocations just because the Allocations source didn't restate the figure — check whether the prior stage's body used "books closed / orderbooks closed" language
- Book-line at Priced: NO new line, NO `Book update:` prefix; appended to end of closing paragraph
  - Case A (final books received, JLM disclosed): `… Final books over EUR1.2bn (incl. EUR250m JLM).`
  - Case A (no JLM disclosed): NO book line in body; `finalBooks` field only
  - Case B (no final book): `… Books last heard over EUR2.5bn.`
- Timing statements: always end of latest live line, never on own line or attached to carried-forward paragraph
- Book Update: previous timing removed from standing paragraph AND appended to end of Book update line — e.g. `Book update: Books over GBP1.25bn (Incl. GBP100m JLM). Books open, today's business.` If the book update line has no timing appended, flag it. CBA 14690082 (2026-09-28): timing "Books open, today's business." was dropped entirely instead of being moved.
- **Book Update body opener — "IPTs remain…" / "Guidance remains…" only when the stage is UNCHANGED from the prior update.** If the prior update was IPTs and this Book Update keeps IPTs (no level change), opener → `IPTs remain…`. If the prior update was Guidance and this Book Update keeps Guidance, opener → `Guidance remains…`. NEVER use "remains" when the stage itself has changed (e.g. IPTs → Guidance in the same update — that opener stays `Guidance is…` because it's a new stage, not a continuation). This rule does NOT apply once spread is set (Spread set / Launched / Final Terms stages).
- `Final books over` vs `Final books above` — interchangeable; don't flag either wording

## TRANCHE FORM RULES
- **`tranches[i].figi` — CRITICAL: flag null at EVERY stage from Mandate/IPTs/Guidance onwards, not just at Priced.** This requires fetching the full deal record via `news <cat> <id>` — the `search` summary does NOT include tranche FIGI. When flagging, ALSO tag `<@U09GENPJNQ5>` (Bloomberg IG Europe) AND `<@U09GGGDB286>` (Bloomberg EM) alongside the reactor. Missing FIGI at Guidance = flag, missing at IPTs = flag, missing at Mandate = flag. Never mark Clean without explicitly checking `tranches[i].figi` in the full news record.
- `currency` — matches source
- `volume` — matches source (`bmk`, `300m`, `1bn`)
- `structure` — matches source (9-char cap); sub-2yr use fractional years (`1.5y` not `18m`)
- `priceEvolution` — matches current level; `a` suffix for area (pre-spread-set); no `a` once firm; ~14 char limit; a range format (e.g. `MS+145/150`) already implies area — NEVER add `a` suffix to a range; `a` suffix only required on single-point levels (e.g. `MS+105a`); **SONIA Daily Margin (DM) — use `SONIA+` prefix (e.g. `SONIA+100a`), NEVER `SDM` — SDM causes confusion and is not used**
- `bookOrRating` — HG: `JT-LEADS` if >3 BRs; for exactly 3 BRs, **DO NOT FLAG — `JT-LEADS` is always acceptable at 3 banks (names sometimes won't fit); 3-bank deals are a no-flag zone regardless of what is present**; for ≤2 BRs, **must use bank names** (e.g. `NWG/DB` for Natwest + Deutsche). EM: ratings shorthand (M/S/F) — use EXPECTED ISSUE ratings (not obligor/guarantor ratings); when issue rating differs from obligor rating, the issue rating is correct — NEVER flag it as missing the obligor's rating. **EM ratings format: if ALL three agencies unrated, use `NR/NR/NR` — NEVER `///`; if at least one rating exists, `/` is acceptable as placeholder for missing agencies (e.g. `A//`, `A/BBB/`). This ratings format applies to EM tranches only — HG `bookOrRating` always uses bookrunner names/JT-LEADS, never ratings.** **Field has a 12-character limit (including `/` separators)** — when suggesting bank-name values, use abbreviated names if needed (e.g. `HSBC/LYD/RBC` not `HSBC/Lloyds/RBC`). Never suggest a value that exceeds 12 characters.
- `timing` — matches source; Mandate format: `i/c DD Mon>` (calls) or `i/m DD Mon>` (meetings); `>` for series; dash for ranges; launch phrase beats call dates; if source gives no specific date ("in the near future", "subject to market conditions"), vague timing is acceptable — don't flag format; NEVER flag `this week` when source says "in the near future" or "near future, subject to market conditions" — `this week` is the correct BR encoding for that phrasing; if near end of week, `w/c DD Mon` with the following Monday's date (e.g. `w/c 20 Sep`) is also acceptable. **`>` is REQUIRED when source says "a series of" calls/meetings** — e.g. source "a series of fixed income investor calls" → timing must be `i/c DD Mon>` not `i/c DD Mon`. NEPI Rockcastle 14771162 (2026-11-18): bot missed `>` because source said "series of".
- When source explicitly states a pricing day (e.g. "pricing Friday", "pricing today"), timing = that day name (e.g. `Friday`) — this overrides any investor call date; NEVER flag a pricing-day timing as wrong because a call date also exists in the source
- **`timing` at Final Terms / Launched stage MUST be `"launched"` — flag any other value.** Once a deal reaches Final Terms or Launched (both size AND spread set), `tranches[i].timing` must be `"launched"`. If it still says `"today"`, a day name, or any other value, flag it: `timing: "today" → "launched"`. NEVER flag `launched` → `today`; DO flag `today` → `launched` (or any non-launched value → launched). Banque Stellantis France 14740569 / NIB 14740559 (2026-11-03): bot missed timing still set to `"today"` after deal reached Final Terms. Exception: `"DROPPED"` is valid for a dropped tranche.
- **`timing` — `today` stays `today`; future days use the day name** — `today` is correct when source says "today's business" or "expected to price today"; NEVER flag `today` as stale or convert it to a day name. When source says "expect tomorrow's business" or names a specific future day in the current week, use the actual day name (e.g. `Tuesday`), not the word `tomorrow`. Kroger 14690240 (2026-09-28): source "Expected to price today" → `today` is correct, not `Monday`.
- `banks.active[]` — **NEVER flag a bank that should be REMOVED due to being dropped in a later update.** Once a bank appears at any stage it stays in banks.active — a bank present at Guidance but absent at Priced is intentionally kept. Only flag: (1) a bank that needs to be ADDED (appears in source but missing from BR), or (2) a bank that is factually WRONG (e.g. HSBC listed but source says Barclays — wrong bank, not just a dropped one). NEVER flag count mismatches caused purely by a bank being dropped between stages. Binzhou Caijin 14721337 (2026-10-21).
- `banks.active[]` count == source active-JLM count **for that specific tranche** (dedupe first; Co-managers excluded)
- **NEVER cross-check `banks.active` counts across tranches** — on multi-currency deals each tranche has its own bookrunner list; the EUR tranche may legitimately have fewer banks than the USD/HKD/CNH tranches. Count only against what the source says for that tranche, not what sibling tranches have. HKSAR 14690004 (2026-09-28): EUR tranche correctly had 12 banks while siblings had 13.
- `banks.passive[]` — GCs/Sr Co-Leads/passive JLMs only (NOT Co-managers)
- Parent deal fields: body = `deal.message` (not `deal.body`); banks = `tranche.banks.active` (not `tranche.dealBanks.active`)

## DEAL FLAGS RULES
- `activeWeb` = true, `activeBloomberg` = true, `notifyMobile` = true
- `hgDetails.regionAmericas` = true iff USD tranche + US targeting (HG only; skip for EM)
- `hgDetails.highYield` correct; if true, `hyExpectedPageId` populated (`HYRE##`)
- `hgDetails.coveredBonds` = true iff covered bond
- `emDetails.regionLatam`/`regionCeemea`/`regionAsia`/`feedEmrd` — correct for EM
- `expectedPageId` populated pre-priced; clears on Priced (don't flag null on Priced). **ANY `highYield:true` deal — whether pure-HY or dual-feed — NEVER flag `expectedPageId` null; only `hyExpectedPageId` applies.** `feedIgrd:true` on an HY deal does NOT mean `expectedPageId` is required — the HY page (`hyExpectedPageId`) is the correct and only page for HY deals. (Incident: 14710470 at Mandate — bot incorrectly flagged `expectedPageId` null on dual-feed HY deal with `hyExpectedPageId=HYRE7` already set.)
- `expectedPageCount` = min(len(tranches), 5) — pre-priced only
- `hyExpectedPageId` — pre-priced only; clears on Priced (don't flag null on Priced — same rule as expectedPageId)
- `pricedDeals[]` empty at Allocations Out — NOT a flag (body-update stage only)
- EM deals: skip regionAmericas check and pricedDeals[] empty check (HG-only)

## PRICED-DEAL FORM RULES
- **GOVERNING PRINCIPLE: every field below must be checked for CORRECTNESS against the source term sheet, not just presence/non-null.** "Populated" and "correct" are different things — a field can be non-null and still wrong (e.g. `fpr: 100` when the source said `99.858`). Where a rule below only mentions flagging a null/missing value, that's shorthand for "obviously flag if missing" and does NOT mean skip checking the value when it IS populated. Check every tranche's own priced-deal record against that SAME tranche's source line independently — do not stop checking once one tranche or one field looks right.
- **`pre_check.py` now also mechanically loops EVERY priced record** (not just the first) for the isin/figi/bloombergCode/format-flag/statsCategories checks, and deterministically cross-checks `fpr` against the body's own "Reoffer X" mentions per tranche, by position. This is a safety net independent of your own thoroughness, but it only catches body-vs-form drift — if the body itself also has the wrong value (both wrong vs the real source), it won't be caught mechanically, so you must still independently verify every tranche's `fpr`/`spread`/`yield` against the actual source term sheet, not just trust the mechanical pass caught it.
- ALWAYS use deal's actual `_category` (em/hg) for priced API calls — never default to hg
- Field names: `moodysRating`/`snpRating`/`fitchRating` (NOT `moodys`/`snp`/`fitch`)
- **Ratings (`moodysRating`, `snpRating`, `fitchRating`) — check BOTH presence AND correctness against source:** flag if a rating is null when the source gives it, AND flag if a stored rating doesn't match what the source states for that tranche (e.g. source says `Baa1`, form has `Baa3` — flag the mismatch). Use the EXPECTED ISSUE rating, not the obligor/guarantor rating.
- **Ratings order is always Moody's / S&P / Fitch** — `Aaa//AAA` = Moody's Aaa, S&P blank, Fitch AAA; this IS correct; NEVER flag `X//Z` as wrong order or suggest `/X/Z`
- Moody's stored ALL-CAPS: `BAA3` = `Baa3`; normalise before comparing
- S&P underscore: `BBB_PLUS` = `BBB+`, `A_MINUS` = `A-`
- Cross-over: ANY IG rating → treat as IG
- **`settlementDate` — NOT a priced-deal form field; NEVER flag it as missing or wrong on the priced record.** Settlement date lives in the body (pricing message), not the priced form. 14721332 (2026-10-22).
- **`maturityDate` — check BOTH presence AND correctness:** must match the source's stated maturity date for that tranche. A date off by even one day is a defect. Derive from the source maturity (e.g. "due 16 October 2056" → `2056-10-16`).
- **`couponRate` — check BOTH presence AND correctness:** must match the source's stated coupon % for that tranche. For FRN/floating-rate tranches this field may legitimately be absent; for fixed-rate tranches it must be populated and match the source coupon to two decimal places.
- `isin`, `figi`, `bloombergCode` — all three MUST be populated AND match the source's value for that exact tranche (ISIN/FIGI/ticker from the term sheet or bbg-lookup message) — null = flag, but so is a populated value that doesn't match the source
- `tranches[i].figi` null — check from the deal's first stage (Mandate/IPTs/Guidance) onward; `pricedDeals[i].figi` null — check at Priced. Missing FIGI is NEVER a reason to mark a deal "flagged" — see FIGI REACTION RULES below.
- **FIGI REACTION RULES — missing FIGI uses a softer format (does NOT trigger exclamation):**
  - FIGI missing, no other errors → post `:white_check_mark:` clean message, then append Bloomberg terminal tags + "tranche FIGI not populated" Fix section below the clean line. React `double-tick` + `figi`. Do NOT tag the associate.
  - FIGI missing + other real errors → normal flagged message (tag associate line 1), append FIGI fix bullet(s) at END of Fix list, add Bloomberg terminal tags on line 2. React `exclamation` + `figi`.
  - FIGI populated → no figi reaction regardless of other verdict.
  - Bloomberg terminals to tag when FIGI missing: `<@U09GENPJNQ5>` (Bloomberg - IG Europe) + `<@U09GGGDB286>` (Bloomberg - EM) — always tag both.
- `cusip` — NOT on priced form; never flag
- Dual-ISIN: only one stored (usually RegS `XS…`); don't flag other missing
- Format flags: EXACTLY ONE true of `dealRegsOnly`/`deal144aOnly`/`deal144aRegs`/`secRegistered`/`hg3a2`/`hgSecExempt` — AND it must be the ONE that matches the source's actual stated distribution (e.g. source says "144A/RegS" → `deal144aRegs`; "Reg S only" → `dealRegsOnly`); having exactly one true is not sufficient if it's the WRONG one
- `finalBooks` — **CRITICAL: Case A vs B is determined by SOURCE LANGUAGE, NOT by whether `finalBooks` is populated.** A populated `finalBooks` field does NOT mean the body should say "Final books" — the associate may have incorrectly populated it. Determine Case A vs B purely from: (A) source/body explicitly says "final books", "books closed", or "orderbooks closed" → Case A; (B) anything else ("books over X", "books in excess of X", mid-book figure with no close language) → Case B: `Books last heard over X`. For Case B: `finalBooks` must be null (flag if populated), `additionalInfo` must mirror the "Books last heard over X" string. NEVER infer Case A from `finalBooks` being populated.
- **`spread` field — when source gives TWO spreads (mid-swap AND government bond), priced form MUST use the mid-swap spread.** When source states both e.g. "MS+190bps and OBL 2½ 29 +215.9bps", the priced-form `spread` field takes the mid-swap value (`MS+190`). The government bond spread (OBL/FRTR/DBR/UKT/UST etc.) goes in the body/pricing message only. Body should list MS spread first, then the benchmark spread. Flag if: (1) priced form has the government bond spread when source also gave an MS spread; (2) body is missing either spread when source gave both. Alior Bank 14741156 / Paprec 14741156 (2026-11-05): bot used OBL/benchmark spread in form instead of MS spread — flagged by client.
- `fpr` (reoffer price), `spread`, `yield` — **check BOTH presence AND correctness against the source, per tranche**: if source gives a reoffer price → `fpr` must be populated AND numerically match the source's reoffer price for THAT tranche (e.g. source says 99.858, `fpr: 100` is WRONG even though it's non-null — flag the wrong value, not just nulls); same for `spread` vs the source's benchmark spread and `yield` vs the source's yield/YTM. Do NOT flag these as missing if the source does not provide them (some deals have no benchmark spread; FRN deals often have no yield). On a multi-tranche deal, check this independently for EVERY tranche's own priced-deal record against that SAME tranche's source line — don't stop after the first tranche checks out.
- `finalBooks` vs `additionalInfo Books last heard` — mutually exclusive
- **`finalBooks` at Priced — check BOTH the form and whether the book line is present in the body.** Four sub-cases: (A-JLM body) body has "Final books over X (incl. JLM)" → `finalBooks` must be populated; (B body) body has "Books last heard over X" → `finalBooks` must be null and `additionalInfo` must mirror; (C no body line) body has NO book line → check dealHistory for a prior books figure and apply whichever sub-case fits: (C-i) prior had "Final books over X (incl. JLM)" → body must carry this forward AND `finalBooks` must be populated; (C-ii) prior had "Final books over X" WITHOUT JLM → NO body line is correct (never goes in body), but `finalBooks` MUST be populated on the form — flag if null; (C-iii) prior had "Books last heard over X" → body must carry it forward + `additionalInfo` mirrors + `finalBooks` null; (C-iv) no prior books figure anywhere → no flag. The mechanical pre-check handles the dealHistory scan and JLM detection. Intesa Sanpaolo 14740808 (2026-11-04): finalBooks null missed. HASI JSN 14750346 (2026-11-09): false positive. Deal 14760284 (2026-11-10): bot wrongly said "append to body" for Case C-ii (no JLM).
- `leagueTable` — true by default; false only for: maturity <18m (HG) / <365d (EM), size <USD100m equiv (HG only — size threshold does NOT apply to EM deals), ABS/CDO, domestic-only
- Hard call/put BEFORE 18m (HG) or BEFORE 365d (EM) → `leagueTable=false`; Make Whole Calls are excluded from this rule (MWC does NOT disqualify)
- NC1 structure (non-call 1 year = hard call at 12 months) → `leagueTable=false` for HG (12m < 18m threshold); ALWAYS flag `leagueTable=true` on any NC1 deal as a defect
- `additionalInfo` required tags: HY → `UOP:` shorthand (GCP/Aqui/Recap/Refi/Capex); EuGB; MC/PC (only if source explicitly states collateral); Sukuk; ESN; Kangaroo; Samurai; sub-year par call
- Boolean correlations: `covered`↔Covered Bond, `green`↔Green, `sustainable`↔Sustainable, `sustainabilityLinked`↔SLB, `social`↔Social, `seniorPreferred`↔SP, `seniorNonPreferred`↔SNP, `coc`↔CoC, `mwc`↔MWC, `cuc`↔CUC, `subordinated`↔Sub, `tier`↔AT1/T2
- Blue Bond tranche: `green=true` MUST be set in the priced-deal form (blue bonds fall under the green classification); `additionalInfo` should also note "Blue Bond"
- opCo/holdCo whitelist ONLY: UK/Swiss/US/JP banks + ING + Nationwide + Softbank; false for all others incl Korean, EM, covered bonds, corporates, SSA
- Taps: **`Bond increase` checkbox in the tranche must be ticked from IPTs onwards and remain ticked throughout the deal — flag if not ticked at any stage**; also add onto original priced record via `Increase nominal`; `nominalSecond` = original + increase; tap ISIN = original bond ISIN
- Bank counts: `dealBanks.active` = source active-JLM count; Co-managers excluded
- Re-fetch priced record immediately before posting flag (live edits by desk)
- statsCategories: GEOGRAPHY + INVESTOR must each sum to 100.0 (0.1 rounding OK)

## Spread Benchmark Table (priced-form `spread` field)
| Ccy | FXD prefix | FRN prefix |
|---|---|---|
| USD | `SMS+` | `SOFR+` |
| GBP | `SMS+` | `SONIA+` |
| CHF | `SARON+` | — |
| JPY | `TMS+` | — |
| EUR | `MS+`/`B+`/`OAT+` | `E+` |
| CAD | `CGB+` | — |
| SGD | `SORA+` | — |
| SEK | `MS+` | `S+` |

Strip source tenor prefixes (`3mS+`, `6mE+`, `3mL+`). Primary spread only (Gilts for GBP, Treasuries for USD). For EUR reset bonds (T2/AT1) the reset margin IS the launch MS spread — `MS+X` in the spread field is always correct even if the source also quotes a government bond equivalent (B+/DBR/OBL); NEVER flag `MS+X` as "post-first-reset margin, not the launch spread" — that characterisation is wrong. 14798414 (2026-12-01).

## BOOK-LINE RULES (summary)
- **`Book update:` = genuine demand figure only, own line, timing appended after on the same line** — e.g. `Book update: Books over EUR1.2bn. Books open, today's business.`; if no demand figure, timing/sizing goes inline at end of paragraph with no prefix
- Allocations: own line, `Book update:` prefix required; `Final books over <X>.` when source gives final books at Allocations; `Books last heard over <X>.` when figure carries from a prior update (source didn't restate it)
- Priced Case A (JLM disclosed): appended to closing paragraph: `Final books over <X> (incl. <Y> JLM).`
- Priced Case A (no JLM figure — source omits JLM amount or says `excl. JLM` without a figure): NO book line in body at all; `finalBooks` field in priced-deal form only — never suggest appending `(excl. JLM)` to body
- Priced Case B: appended: `Books last heard over <X>.`; mirror in `additionalInfo`; `finalBooks` null
- JLM handling: LATEST book update only; if latest didn't disclose JLM, no parenthetical
- `finalBooks` field: millions of tranche ccy (1200 = EUR1.2bn)
- Priced: flag new line or `Book update:` prefix (run regex at Priced stage ONLY, not Allocations)

## GENERAL RULES
- All bookrunners default Active unless source explicitly marks Passive
- Period-separated bank stays Active
- Slack images are readable — NEVER `skipped_image_unreadable`; download and read
- Empty-text messages: check for table blocks / HTML attachments before skipping
- `dealHistoryEntries[]` carries forward fields from prior updates — check before flagging missing
- Benchmark date: spell out month + year
- Clean verdict: no @-mention, short one-liner
- Flagged verdict: tag reactor as first line, `:warning:` header, Fix bullets, keep SHORT
- When correcting wrong clean: remove :double-tick:, add :exclamation:, chat.update the post
- Stale BR record (`changedAt` < Slack ts): wait one tick before flagging
- Canadian bail-inable = SNP (`seniorNonPreferred=true`)
- Source `max` → `(max.)` in headline after size; source `expected` → `(exp.)`; source minimum → `+` or `(min.)`
- Firm (WNG/no qualifier) → no tag
- At Priced/Allocations-after-Priced: size is firm, no qualifiers permitted
