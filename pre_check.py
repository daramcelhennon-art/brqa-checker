#!/usr/bin/env python3
"""
Pre-check: pure-code QA checks run BEFORE Claude.

Handles two cases without invoking Claude at all:
  1. Non-deals (tender/LM/exchange/consent) → post "skipped", react nothing
  2. Mechanical field failures on the BR record → post flags, react exclamation

If the message passes all mechanical checks the script exits 0 with
PRE_CHECK=needs_ai printed, and Claude runs normally.

Env:
    SHARD_FILE          — path to shard JSON (array of Slack messages)
    STATE_DELTA_FILE    — path to write {ts: {checked_at, verdict}} delta
    SLACK_BOT_TOKEN     — bot token
    BR_USERNAME / BR_PASSWORD — for cookie refresh fallback
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import unicodedata
from pathlib import Path
from urllib import request

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bondradar_api import BondRadar
from slack_post import bot_already_in_thread, post_thread
from slack_react import add_reaction

CHANNEL = "C09JX51GAKH"

# Tagged on a missing tranche-level FIGI so the Bloomberg feed accounts can
# action it directly, rather than the flag just sitting for a human to notice.
BLOOMBERG_IG_EUROPE_USER_ID = "U09GENPJNQ5"
BLOOMBERG_EM_USER_ID = "U09GGGDB286"

# ── non-deal keyword filter ────────────────────────────────────────────────
NON_DEAL_PATTERNS = re.compile(
    r"\b(tender offer|exchange offer|consent solicitation|liability management"
    r"|buyback|buy-back|LM exercise|repurchase offer|self tender"
    # "make whole" only in LM context — NOT "make whole call" which is a bond covenant
    r"|make whole\s+(?:offer|redemption|purchase|tender))\b",
    re.IGNORECASE,
)

# ── stage detection ────────────────────────────────────────────────────────
STAGE_RE = re.compile(
    r":\s*(Priced|Allocations\s+Out|Allocations|Book\s+Update|Revised\s+Guidance"
    r"|Guidance|Launched|Final\s+Terms|IPTs|Mandate)(?:\s+at\b[^:]*)?$",
    re.IGNORECASE,
)

# ── format flags (exactly one must be true on priced form) ─────────────────
FORMAT_FLAG_FIELDS = [
    "dealRegsOnly", "deal144aOnly", "deal144aRegs",
    "secRegistered", "hg3a2", "hgSecExempt",
]


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _slack_token() -> str:
    tok = os.environ.get("SLACK_BOT_TOKEN")
    if tok:
        return tok
    envf = Path.home() / ".bondradar-env"
    if envf.exists():
        for line in envf.read_text().splitlines():
            if line.startswith("SLACK_BOT_TOKEN="):
                return line.split("=", 1)[1].strip()
    raise RuntimeError("SLACK_BOT_TOKEN not set")


def _post(channel: str, thread_ts: str, text: str) -> None:
    if bot_already_in_thread(channel, thread_ts):
        print(f"  already posted in thread {thread_ts}, skipping")
        return
    post_thread(channel, thread_ts, text)


def _react(channel: str, ts: str, emoji: str) -> None:
    try:
        add_reaction(channel, ts, emoji)
    except Exception as e:
        print(f"  react {emoji} failed: {e}", file=sys.stderr)


def _write_delta(delta_path: str, ts: str, verdict: str) -> None:
    existing = {}
    if Path(delta_path).exists():
        try:
            existing = json.loads(Path(delta_path).read_text())
        except Exception:
            pass
    existing[ts] = {"checked_at": _now(), "verdict": verdict}
    Path(delta_path).write_text(json.dumps(existing, indent=2))


def _stage_from_headline(headline: str) -> str | None:
    m = STAGE_RE.search(headline or "")
    if m:
        return m.group(1).replace(" ", "_").lower()
    return None


def _has_accents(text: str) -> bool:
    for ch in text:
        if ord(ch) > 127 and unicodedata.category(ch).startswith("L"):
            return True
    return False


def _stats_sum_ok(cats: list[dict], category_type: str) -> tuple[bool, float]:
    """Return (ok, total) for a given statsCategories type."""
    total = sum(
        float(c.get("percentage", 0))
        for c in cats
        if c.get("type") == category_type
    )
    return abs(total - 100.0) <= 0.15, total


def check_deal(br: BondRadar, cat: str, deal: dict, source_text: str) -> tuple[list[str], bool]:
    """Run all mechanical checks. Returns (flag strings, tag_bloomberg)."""
    flags: list[str] = []
    tag_bloomberg = False
    deal_id = deal["id"]
    headline = deal.get("headline") or ""
    body = deal.get("message") or ""
    stage = _stage_from_headline(headline)
    hg = deal.get("hgDetails") or {}
    em = deal.get("emDetails") or {}

    # 0. FIGI checks are handled entirely by Claude's AI pass (tick_shard_prompt.txt)
    # with the softer "clean + figi emoji" format. pre_check.py no longer flags FIGI
    # so that missing-FIGI deals don't get an exclamation reaction that drowns out
    # real errors.

    # 0a. ** prefix check — PAUSED pending rule clarification.

    # 0b. At Final Terms / Launched stage, every tranche timing must be "launched".
    # This runs even when pre_check fires first (Claude's AI pass is skipped in that path),
    # so a wrong timing alongside a headline flag would otherwise be silently missed.
    if stage in ("final_terms", "launched"):
        try:
            full = br.get_news(cat, deal_id)
            tranches = full.get("tranches") or []
            for i, tranche in enumerate(tranches):
                t = (tranche.get("timing") or "").strip().lower()
                if t and t not in ("launched", "dropped"):
                    label = f"tranches[{i}]" if len(tranches) > 1 else "tranche"
                    flags.append(
                        f"`{label}.timing` — `{tranche['timing']}` → `launched` "
                        f"(deal is at {stage.replace('_', ' ')} stage; must be `launched` once size and spread are set)"
                    )
        except Exception as e:
            print(f"  timing check failed for {deal_id}: {e}", file=sys.stderr)

    # 1. highYield requires hyExpectedPageId (pre-priced only; skip if stage unknown)
    if hg.get("highYield") and stage not in (None, "priced"):
        hype = hg.get("hyExpectedPageId")
        if not hype:
            flags.append("`hyExpectedPageId` — null → populate HYRE## (`highYield=true` requires it)")

    # 3. Common terms: count on multi-tranche body
    ct_count = body.count("Common terms:")
    if ct_count > 1:
        flags.append(f"`Common terms:` appears {ct_count}× in body — must be exactly 1 on multi-tranche")

    # 4. Accentuated chars in body (not at Mandate)
    if stage and stage != "mandate" and _has_accents(body):
        bad_chars = [ch for ch in body if ord(ch) > 127 and unicodedata.category(ch).startswith("L")]
        # Find first occurrence with surrounding context
        first_bad = bad_chars[0] if bad_chars else ""
        idx = body.find(first_bad) if first_bad else -1
        context = body[max(0, idx - 20):idx + 20].replace("\n", " ").strip() if idx >= 0 else ""
        unique = "".join(dict.fromkeys(bad_chars))[:10]
        flags.append(f"Body contains accented characters — strip diacritics: {unique!r} (near: \"{context}\")")

    # 5. Priced-form checks (only when stage == priced)
    # Loop EVERY priced record, not just pricedDeals[0] - a multi-tranche
    # deal has one priced record per tranche, and checking only the first
    # silently blind-spots every other tranche. This was a real miss: a
    # ratings issue got caught on Tranche A while Tranche B/C's own priced
    # records (including a wrong fpr on C) were never mechanically checked.
    if stage == "priced" and deal.get("pricedDeals"):
        # Reoffer prices mentioned in the body, in order of appearance -
        # used below for a deterministic fpr cross-check per tranche.
        body_reoffers = re.findall(r"[Rr]eoffer\s+(\d+(?:\.\d+)?)", body)

        for tranche_idx, priced_summary in enumerate(deal["pricedDeals"]):
            priced_id = priced_summary["id"]
            try:
                pd = br.get_priced_deal(cat, priced_id)
            except Exception as e:
                print(f"  could not fetch priced deal {priced_id}: {e}", file=sys.stderr)
                continue
            if not pd:
                continue

            label = f"pricedDeals[{tranche_idx}]" if len(deal["pricedDeals"]) > 1 else "priced record"

            # 5a. isin / bloombergCode must be populated (figi handled by Claude AI pass).
            # Re-fetch once before flagging — priced form may not yet be saved
            # if the associate is still entering codes when the bot runs.
            missing_fields = [f for f in ("isin", "bloombergCode") if not pd.get(f)]
            if missing_fields:
                try:
                    pd2 = br.get_priced_deal(cat, priced_id)
                    missing_fields = [f for f in missing_fields if not pd2.get(f)]
                except Exception:
                    pass
            for field in missing_fields:
                flags.append(f"`{label}.{field}` — null → must be populated on priced record")

            # 5b. Exactly one format flag true (which ONE is correct is
            # source-dependent - Claude's AI pass checks that; this only
            # catches the structurally-impossible zero-true/multi-true case)
            true_flags = [f for f in FORMAT_FLAG_FIELDS if pd.get(f)]
            if len(true_flags) == 0:
                flags.append(f"`{label}` Format flags — none set; exactly one of {FORMAT_FLAG_FIELDS} must be true")
            elif len(true_flags) > 1:
                flags.append(f"`{label}` Format flags — multiple set ({true_flags}); exactly one must be true")

            # 5b-ii. seniorPreferred / seniorNonPreferred are mutually exclusive.
            sp  = pd.get("seniorPreferred")
            snp = pd.get("seniorNonPreferred")
            if sp and snp:
                flags.append(
                    f"`{label}` — `seniorPreferred` and `seniorNonPreferred` are both true; "
                    "they are mutually exclusive — only one can apply"
                )

            # 5c. statsCategories each sum to 100.0 (±0.15)
            cats_data = pd.get("statsCategories") or []
            if cats_data:
                for cat_type in ("GEOGRAPHY", "INVESTOR"):
                    ok, total = _stats_sum_ok(cats_data, cat_type)
                    if not ok:
                        flags.append(
                            f"`{label}.statsCategories` {cat_type} sums to {total:.1f} — must be 100.0"
                        )

            # 5e. Book-line carry-forward check at Priced stage.
            # Three cases:
            #   Case A-JLM: body says "Final books over X" → finalBooks must be populated.
            #   Case B: body says "Books last heard over X" → finalBooks must be null.
            #   No body book line: check dealHistory — if any prior update mentioned a books
            #   figure it must be carried forward to the Priced body. If no prior update ever
            #   had a books figure, finalBooks null is fine.
            if tranche_idx == 0:
                has_final_books_body = bool(re.search(r"[Ff]inal books", body))
                has_last_heard_body = bool(re.search(r"[Bb]ooks last heard", body))
                final_books_val = pd.get("finalBooks")

                # Case A-JLM: body says "Final books over X" → finalBooks must be populated
                if has_final_books_body and final_books_val is None:
                    flags.append(
                        "`priced record.finalBooks` — null, but body says 'Final books over X'; "
                        "populate `finalBooks` with the books figure in millions of tranche currency"
                    )
                # Case B: body says "Books last heard" → finalBooks must be null
                elif has_last_heard_body and final_books_val is not None:
                    flags.append(
                        f"`priced record.finalBooks` — {final_books_val} but body says 'Books last heard' (Case B); "
                        "set `finalBooks` to null for Case B deals"
                    )
                # No book line in body — check deal history for a prior books figure.
                # Three sub-cases based on what the prior update said:
                #   (i)  "Final books over X" WITH JLM → body must carry it forward
                #   (ii) "Final books over X" WITHOUT JLM → NO body line; finalBooks form must be populated
                #   (iii) "Books last heard over X" → body must carry it forward + additionalInfo
                elif not has_final_books_body and not has_last_heard_body:
                    try:
                        full_news = br.get_news(cat, deal_id)
                        history = full_news.get("dealHistory") or []
                        prior_final_re = re.compile(
                            r"[Ff]inal\s+books\s+(?:over|above)\s+\S+", re.IGNORECASE
                        )
                        prior_last_re = re.compile(
                            r"[Bb]ooks\s+last\s+heard\s+over\s+\S+", re.IGNORECASE
                        )
                        jlm_re = re.compile(r"\(incl\.?\s+\w*\s*JLM", re.IGNORECASE)

                        prior_match = None
                        prior_match_type = None  # 'final' or 'last_heard'
                        prior_has_jlm = False

                        for entry in reversed(history):
                            msg = entry.get("message") or ""
                            mf = prior_final_re.search(msg)
                            if mf:
                                prior_match = mf.group(0)
                                prior_match_type = "final"
                                prior_has_jlm = bool(jlm_re.search(msg[mf.start():mf.start() + 120]))
                                break
                            ml = prior_last_re.search(msg)
                            if ml:
                                prior_match = ml.group(0)
                                prior_match_type = "last_heard"
                                break

                        if prior_match_type == "final" and prior_has_jlm:
                            # Case A with JLM: body must carry line forward
                            flags.append(
                                f"`priced body` — book line missing; prior update had '{prior_match}' (with JLM). "
                                "Carry 'Final books over X (incl. JLM)' to end of closing paragraph "
                                "and populate `finalBooks` with the figure in millions of tranche currency."
                            )
                        elif prior_match_type == "final" and not prior_has_jlm:
                            # Case A without JLM: NO body line; finalBooks form is the only place
                            if final_books_val is None:
                                flags.append(
                                    f"`finalBooks` — null; prior update had '{prior_match}' (no JLM — "
                                    "does NOT go in body, form only). "
                                    "Populate `finalBooks` with the figure in millions of tranche currency."
                                )
                            # else: finalBooks populated, body correctly silent — all good
                        elif prior_match_type == "last_heard":
                            # Case B: body must carry "Books last heard over X" forward
                            flags.append(
                                f"`priced body` — book line missing; prior update had '{prior_match}'. "
                                "Append 'Books last heard over X' to end of closing paragraph "
                                "and mirror in `additionalInfo`. Leave `finalBooks` null."
                            )
                        # else: no prior books figure — no flag
                    except Exception as e:
                        print(f"  deal history book check failed for {deal_id}: {e}", file=sys.stderr)

            # 5d. fpr vs the body's own stated "Reoffer X" for this tranche,
            # by position - a deterministic safety net independent of the AI
            # pass's thoroughness. Only fires when we can confidently pair
            # one reoffer mention to one priced record (counts match); a
            # mismatched count means the body format isn't what we expect,
            # so skip rather than risk a wrong pairing / false positive.
            if len(body_reoffers) == len(deal["pricedDeals"]) and tranche_idx < len(body_reoffers):
                body_fpr = body_reoffers[tranche_idx]
                form_fpr = pd.get("fpr")
                if form_fpr is not None:
                    try:
                        if abs(float(body_fpr) - float(form_fpr)) > 0.001:
                            flags.append(
                                f"`{label}.fpr` — {form_fpr} → body says Reoffer {body_fpr} for this tranche, form doesn't match"
                            )
                    except (TypeError, ValueError):
                        pass

    return flags, tag_bloomberg


def process_message(br: BondRadar, msg: dict, delta_path: str) -> str:
    """Process one Slack message. Returns verdict string."""
    ts = msg["ts"]
    text = msg.get("text") or ""

    # ── 1. Non-deal skip ───────────────────────────────────────────────────
    # Only check the first 3 lines — real tender/LM/buyback messages declare
    # themselves in line 1. New-issue mandates may reference "tender offer"
    # in the use-of-proceeds paragraph (lines 4-5+) and must not be skipped.
    header_text = "\n".join(text.splitlines()[:3])
    if NON_DEAL_PATTERNS.search(header_text):
        print(f"  {ts}: non-deal keywords detected — skipping")
        _write_delta(delta_path, ts, "skipped")
        return "skipped"

    # ── 2. Find deal in BR ─────────────────────────────────────────────────
    # Extract issuer from first *** / ★★★ / €€€ header line
    # Bloomberg messages start with a stage word before the colon: "PRICED: Issuer Name..."
    # In that case the stage word is NOT the issuer — use the text after the colon instead.
    _STAGE_PREFIX_RE = re.compile(
        r"^(PRICED|ICED|LAUNCH(?:ED)?|NEW\s+DEAL|FINAL\s+SPREAD|MANDATE"
        r"|GUIDANCE|FINAL\s+TERMS|ALLOCAT(?:ED|IONS?)|BOOK\s+UPDATE"
        r"|REVISED\s+GUIDANCE|UPDATE\s+\#?\d*|IPT[S]?|TALKS?)\s*[:\-]\s*",
        re.IGNORECASE,
    )
    issuer = None
    for line in text.splitlines():
        line = line.strip()
        # Strip common decorators
        clean = re.sub(r"^[*★€\s]+|[*★€\s]+$", "", line)
        if not clean:
            continue
        # If the first meaningful line is a bullet point, the message has no issuer
        # header — defer to Claude (e.g. update messages that start with "- Tap 2031:")
        if clean.startswith("-"):
            break
        # If line starts with a stage prefix word, strip it and use the remainder
        clean = _STAGE_PREFIX_RE.sub("", clean)
        if not clean:
            continue
        # Take everything before the first " – ", ":", or " | "
        # (investor-call messages use "Issuer Name | Fixed Income Investor Calls" format)
        m = re.split(r"\s[–—-]\s|\s*\|\s*|:", clean, maxsplit=1)
        candidate = m[0].strip()
        # Strip deal metadata that follows the issuer name in Bloomberg headers:
        # e.g. "MANDATE: AUCKLAND COUNCIL EUR500M WNG 6YR GREEN SENIOR SECURED BOND"
        # → after stage strip: "AUCKLAND COUNCIL EUR500M WNG ..." → trim at currency+size.
        # This prevents the size/structure tokens from polluting the issuer match.
        candidate = re.split(
            r"\s+(?:EUR|USD|GBP|CHF|JPY|AUD|CAD|SGD|HKD|NOK|SEK|NZD|CNH|CNY)\d"
            r"|\s+\$\d",  # Bloomberg uses $500m not USD500m
            candidate, maxsplit=1, flags=re.IGNORECASE
        )[0].strip()
        # Skip term-sheet field labels (single-word labels before a colon that are
        # NOT company names, e.g. "Timing:", "Issuer:", "Format:", "Ratings:").
        # These appear at the start of tabular term-sheet messages and would cause
        # find_by_issuer to match completely wrong deals. Mapfre false-positive 2026-11-04.
        _FIELD_LABELS = {
            "timing", "issuer", "instrument", "format", "ratings", "rating",
            "status", "currency", "tenor", "size", "maturity", "pricing",
            "settlement", "listing", "coupon", "ranking", "collateral",
            "structure", "denomination", "bookrunners", "bookrunner",
            "managers", "manager", "guarantor", "lei", "proceeds", "use",
            "type", "governing", "joint", "isin", "cusip", "figi",
        }
        if candidate.lower() in _FIELD_LABELS:
            continue
        if len(candidate) > 4:
            issuer = candidate
            break

    if not issuer:
        print(f"  {ts}: could not parse issuer — deferring to Claude")
        return "needs_ai"

    hits = br.find_by_issuer(issuer)
    if not hits:
        print(f"  {ts}: issuer '{issuer}' not found in BR — deferring to Claude")
        return "needs_ai"

    # ── 2b. Currency-aware deal selection ────────────────────────────────────
    # Prefer the hit whose headline currency matches the Slack message currency.
    # This handles issuers with parallel deals in different currencies (e.g. a
    # USD deal and a CNH deal for the same borrower).
    # Search for the currency AFTER the issuer name so we don't mistake a
    # currency code that is part of the issuer name (e.g. "CNH Industrial")
    # for the deal currency. \b word-boundary matches all forms: EUR500m,
    # EUR bmk, EUR benchmark, EUR WNG, bare EUR, etc.
    _CCY_RE = re.compile(
        r'\b(EUR|USD|GBP|CHF|JPY|AUD|CAD|SGD|HKD|NOK|SEK|NZD|CNH|CNY)\b',
        re.IGNORECASE,
    )
    slack_first_line = text.splitlines()[0] if text else ""
    _issuer_pos = slack_first_line.upper().find(issuer.upper())
    _ccy_search_from = (_issuer_pos + len(issuer)) if _issuer_pos >= 0 else 0
    slack_ccy_m = _CCY_RE.search(slack_first_line, _ccy_search_from)
    slack_ccy = slack_ccy_m.group(1).upper() if slack_ccy_m else None

    deal = hits[0]
    if slack_ccy and len(hits) > 1:
        for h in hits:
            h_ccy_m = _CCY_RE.search(h.get("headline") or "")
            if h_ccy_m and h_ccy_m.group(1).upper() == slack_ccy:
                deal = h
                break

    cat = deal.get("_category", "hg")
    deal_id = deal["id"]
    headline = deal.get("headline") or ""
    stage = _stage_from_headline(headline) or "unknown"
    print(f"  {ts}: matched deal {deal_id} ({headline[:60]}) stage={stage}")

    # Flag only if, after trying all hits, we still have a currency mismatch —
    # meaning there is genuinely no BR entry for the slack currency.
    if slack_ccy:
        deal_ccy_m = _CCY_RE.search(headline)
        deal_ccy = deal_ccy_m.group(1).upper() if deal_ccy_m else None
        if deal_ccy and deal_ccy != slack_ccy:
            mention = ""
            reactor_id = None
            for r in (msg.get("reactions") or []):
                if r.get("name") == "white_check_mark" and r.get("users"):
                    reactor_id = r["users"][0]
                    break
            if reactor_id:
                mention = f"<@{reactor_id}>\n"
            post_text = (
                f"{mention}:warning: BR QA — id `{deal_id}` at {stage.replace('_',' ').title()} "
                f"— currency mismatch\n"
                f"Fix:\n"
                f"• `deal` — Slack message is a **{slack_ccy}** deal but no BR entry found "
                f"with that currency; closest match {deal_id} is **{deal_ccy}** — check that "
                f"the {slack_ccy} deal has its own BR entry and was updated separately\n"
                f"_(automated · BR QA Checker · pre-check)_"
            )
            _post(CHANNEL, ts, post_text)
            _react(CHANNEL, ts, "exclamation")
            _write_delta(delta_path, ts, "flagged")
            print(f"  {ts}: currency mismatch {slack_ccy} vs all hits — flagged")
            return "flagged"

    # ── 3. Mechanical checks ───────────────────────────────────────────────
    flags, tag_bloomberg = check_deal(br, cat, deal, text)

    if not flags:
        print(f"  {ts}: mechanical checks clean — deferring to Claude for content")
        return "needs_ai"

    # ── 4. Post mechanical flags ───────────────────────────────────────────
    # Find reactor (person who ✅'d the message)
    reactor_id = None
    for r in (msg.get("reactions") or []):
        if r.get("name") == "white_check_mark" and r.get("users"):
            reactor_id = r["users"][0]
            break

    mention_lines = []
    if reactor_id:
        mention_lines.append(f"<@{reactor_id}>")
    if tag_bloomberg:
        mention_lines.append(f"<@{BLOOMBERG_IG_EUROPE_USER_ID}> <@{BLOOMBERG_EM_USER_ID}>")
    mention = ("\n".join(mention_lines) + "\n") if mention_lines else ""
    bullets = "\n".join(f"• {f}" for f in flags)
    post_text = (
        f"{mention}:warning: BR QA — id `{deal_id}` at {stage.replace('_',' ').title()} "
        f"— {len(flags)} field issue{'s' if len(flags) > 1 else ''}\n"
        f"Fix:\n{bullets}\n"
        f"_(automated · BR QA Checker · pre-check)_"
    )

    _post(CHANNEL, ts, post_text)
    _react(CHANNEL, ts, "exclamation")
    _write_delta(delta_path, ts, "flagged")
    print(f"  {ts}: posted {len(flags)} mechanical flag(s)")
    return "flagged"


def main() -> int:
    import traceback
    shard_path = os.environ.get("SHARD_FILE", "shard_0.json")
    delta_path = os.environ.get("STATE_DELTA_FILE", "state_delta_0.json")

    try:
        if not Path(shard_path).exists():
            print("PRE_CHECK=needs_ai")
            return 0

        msgs = json.loads(Path(shard_path).read_text())
        if not msgs:
            print("PRE_CHECK=skipped_empty")
            return 0

        br = BondRadar()
        verdicts = []
        for msg in msgs:
            v = process_message(br, msg, delta_path)
            verdicts.append(v)
            print(f"  verdict: {v}")

        # A mechanical flag only covers a handful of specific fields - it is
        # NOT a substitute for the AI pass's full six-check walk (headline,
        # body, other tranche/priced fields, house style, duplicates, etc).
        # Only a pure non-deal ("skipped") message can skip Claude entirely;
        # "flagged" must still proceed to needs_ai so the rest still gets
        # checked (the mechanical post and the AI pass's post coexist in the
        # thread - see slack_post.py's exclude_marker).
        if all(v == "skipped" for v in verdicts):
            print("PRE_CHECK=done")
            return 0

        print("PRE_CHECK=needs_ai")
        return 0

    except Exception:
        print("PRE_CHECK_ERROR: pre_check.py crashed — falling through to Claude", flush=True)
        traceback.print_exc()
        print("PRE_CHECK=needs_ai")
        return 0


if __name__ == "__main__":
    sys.exit(main())
