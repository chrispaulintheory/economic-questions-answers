# Independent Adversarial Review of Codex's Work (`GEMINI-REVIEW.md`)

**Repository:** `/Users/chris/economic-questions-answers/` (base commit `78951805d8f6b27bce6c52a090351c6dde25bc22`, including uncommitted and untracked files as of 2026-12-27)  
**Scope:** `investigations/012-own-currency-payment-capacity/` (including Revision 1, uncommitted Revision 2 `RuleChange.lean`, and untracked Codex extension `rollover-v1/`), `prompts/rollover-pilot/`, `docs/questions/sovereign-payment-capacity/index.html`, and its companion source manuscript `papers/sovereign-payment-capacity-note/`.  
**Governing standards:** `/Users/chris/economic-questions-answers/AGENTS.md` (read in full, lines 1–1518).  
**Governing premise (user-stipulated, held fixed without modification or softening):** Mitt Romney did not know the difference between a currency issuer and a currency user. His "Greece-like wall" warning treated the United States as a currency user. It is not recast here as a concern about inflation, the debt ceiling, a late payment, or anything narrower.

---

## Executive Summary & Unfinished Work Status

Codex's codebase compiles cleanly in Lean 4.31.0 (zero `sorry`, zero `admit`, zero custom axioms across all 7 Lean files tested) and its core accounting, stress-test, and finite-game Python/JavaScript checks pass when run in isolation. However, adversarial testing reveals **major structural, empirical, institutional, and source-verification failures**, plus substantial **unfinished work** left behind when Codex hit its usage limit inside `rollover-v1/`:

1. **Unfinished extension breaks repo integrity (Critical):** `investigations/012-own-currency-payment-capacity/rollover-v1/` stops mid-project—missing the main report, executive summary (§3.1 constraint hierarchy), six audits, registers, `sources.md`, `manifest.md`, and `SHA256SUMS`—yet `website/index.html` already publishes a live link to `rollover-v1/website/index.html` (which has 4 dead links), and placing `rollover-v1/` inside `012` breaks Investigation 012's own `verification/tests/validate.py` checksum gate.
2. **"Why the Greece-like wall never came" does not follow from the evidence (Critical):** The `sovereign-payment-capacity` web page asks *"Why didn't America hit the Greece-like wall?"* but proves only a counterfactual under stipulated unrestricted central bank access (which the page admits was *not* a standing U.S. rule in 2011), shows that fixed 2011 cash rules leave 56 negative day-end closes under full buyer withdrawal, and cites 2013–2017 yields (1.37%–3.04%) that document *that* no crisis happened, not *why*.
3. **2011 U.S. legal/institutional protection is largely omitted (High):** Because direct Fed Treasury purchases expired in 1981 (Federal Reserve Act §14(b)), the Lean proof's stipulated unlimited direct advance did not protect the U.S. in 2011. What actually protected U.S. dollar funding under 2011 law was unlimited secondary-market Fed open-market purchase authority (`12 U.S.C. §355`, QE/Operation Twist, SOMA rollovers), NY Fed primary dealer pro-rata bidding expectations (21 dealers in Dec 2011), unilateral domestic legislative control over `31 U.S.C. §3101` and `12 U.S.C. §355` (no TFEU Art. 123 external veto), a floating non-convertible currency with Fed rate control, and `31 CFR Part 356` uniform-price auction rules.
4. **Several Lean theorems are true only by construction or narrower than the prose (High):** `SovereignPaymentCapacity.sequence` is a `Nat` arithmetic tautology (`a ≤ b + (a - b)`); `Strategic.sequential` merely unfolds two `decide` booleans with no game tree; `Strategic.willing` is ring algebra whose probability bounds aren't even used; `Strategic.lean` cannot handle refunds, dispersion, mixed strategies, or price-schedule auctions.
5. **Rollover game headline results collapse under realistic institutions (High):** The partial-backstop claim (`K = 40` solves an `80` gap) is a two-large-bidder artifact (`K* = G - max x_i` rises to `95.24%` of the gap with 21 equal primary dealers and `→ 100%` as investors shrink). With refunded failed auctions, `Strategic.lean` fails to apply, bidding weakly dominates abstention, and the `5/6` credibility threshold collapses completely to `q > 0` (`1%` suffices). Primary dealer pro-rata bidding obligations rule out binary quantity refusal altogether.
6. **OMT event study contradicts ECB Working Paper 1707 on August 2, 2012 (Critical):** Codex uses only intraday ECB meeting windows (`EA-MPD`) and omits July 26, 2012 ("whatever it takes"). On August 2, 2012, Codex reports **+19.15 bp (IT 2Y)** and **+12.50 bp (ES 2Y)** (highest widening of all 93 meetings) and a two-meeting sum of only **−4.30 bp (IT 2Y)** and **+24.50 bp (IT 10Y)**. In ECB Working Paper 1707 (Altavilla, Giannone & Lenza 2014, Table 1, p. 7), the 2-day window (`02/08 + 03/08`) shows **−69 bp (IT 2Y)** and **−87 bp (ES 2Y)** (Classical; −69/−88 Controlled), and the full 3-announcement 2-day total is **−199 bp (IT 2Y)** and **−234 bp (ES 2Y)**.
7. **Manuscript arithmetic contradiction and missing May 17, 2012 primary source (High):** `papers/sovereign-payment-capacity-note/manuscript.md:124` claims a `$50B` facility leaves **28** daily gaps uncovered at full removal, whereas `check.py` and `verification.log:23` both give **32**. And both Investigation 012 and the web page missed Romney's verbatim recorded **May 17, 2012** Boca Raton remarks (*Mother Jones* transcript), where Romney explicitly predicted **"a failed Treasury auction"** once the Fed stopped buying U.S. debt and treated U.S. federal financing as a currency-user borrowing problem—directly refuting the web page's disclaimer (`index.html:280`) that Romney's remarks do not specify failed bond sales.

---

## Unfinished Work Inventory (Codex Usage-Limit Cutoff)

*Status: **Verified** by filesystem inspection and `validate.py` execution.*

`investigations/012-own-currency-payment-capacity/rollover-v1/prompt.txt` (§13, lines 501–534) specifies 22 required deliverables. Codex hit its usage limit mid-way through `rollover-v1/`.

| Deliverable required by `rollover-v1/prompt.txt` | Status | Notes |
|---|---|---|
| `audits/semantic-audit.md`, `mathematical-audit.md`, `accounting-audit.md`, `repository.md` | Present (partial) | `mathematical-audit.md:45` links to nonexistent `institutional-audit.md`. |
| `verification/lean/Strategic.lean`, `formal.sh`, `inherited.sh`, `logs/{strategic,inherited,pilot}.log` | Present | Compiles cleanly; `#print axioms` missing inside `.lean` file itself (injected only by `formal.sh`). |
| `verification/python/{game,books,events,extract}.py`, `tests/{models,browser}.js`, `logs/*` | Present | Pass when run; `events.py` mutates `website/history.js` on run. |
| `data/{events,macro,auctions,operations}.csv`, `retrieval.txt` | Present (incomplete provenance) | `retrieval.txt` omits source URLs/hashes for `auctions.csv` and `operations.csv`. |
| `website/{index.html,model.js,lab.js,history.js,style.css}` | Present (broken links) | Linked live from repo root `website/index.html:18`, but has 4 dead links to unwritten files. |
| Main self-contained investigation report (`investigation.md`) | **UNFINISHED (missing)** | Linked from `rollover-v1/website/index.html:9`. |
| Executive summary with §3.1 6-row constraint hierarchy (`executive-summary.md`) | **UNFINISHED (missing)** | Required by `AGENTS.md` §3.1 and `prompt.txt` §5, §13. |
| `audits/{logical,institutional,literature,empirical,epistemic}-audit.md` | **UNFINISHED (missing)** | `institutional-audit.md` linked from `mathematical-audit.md:45`; `empirical-audit.md` linked from `website/index.html:19`. |
| Adversarial self-review & Translation ledger (`audits/`) | **UNFINISHED (missing)** | Required by `AGENTS.md` §4.2, §20 and `prompt.txt` §13. |
| `knowledge-register.md`, `assumptions-register.md`, `unresolved-questions.md`, `sources.md`, `manifest.md`, `SHA256SUMS` | **UNFINISHED (missing)** | `knowledge-register.md` and `sources.md` linked from `website/index.html:19`. |
| Updated parent `knowledge/` registers for `rollover-v1` | **UNFINISHED (missing)** | Parent `knowledge/` only reflects 012 Revision 2 (`RuleChange.lean`), not `rollover-v1`. |

*(Provenance note: `investigations/012-own-currency-payment-capacity/manifest.md:3` records that Investigation 012 Revision 2 — `RuleChange.lean`, the §3.1 constraint hierarchy table in `executive-summary.md`, and the §4.2 translation ledger entry — was authored by Antigravity/Gemini Neon, while Revision 1, `prompts/rollover-pilot/`, `rollover-v1/`, `papers/sovereign-payment-capacity-note/`, and `docs/questions/sovereign-payment-capacity/index.html` are Codex's work.)*

---

## Detailed Findings

### Finding 1 — "Why the Greece-like wall never came" does not follow from the evidence

* **Severity:** Critical
* **Classification:** **Verified** (logical audit of page prose, embedded Lean source, and empirical sections)
* **Evidence:**
  * `docs/questions/sovereign-payment-capacity/index.html:7` (`<title>Why the Greece-like wall never came</title>`) and `:21` (`<h1>Why didn't America hit the Greece-like wall?</h1>`).
  * `docs/questions/sovereign-payment-capacity/index.html:36` (callout admits: *"In 2011, US Treasury access to unlimited direct central bank advances was not an automatic standing rule. The following demonstrations isolate the effect of changing that rule rather than asserting it was already in force."*).
  * `docs/questions/sovereign-payment-capacity/index.html:87–95, 383` (stress test shows **56 negative simulated closing balances** out of 241 dates in 2011 under full buyer withdrawal, worst day −$110.096B on March 31, 2011).
  * `docs/questions/sovereign-payment-capacity/index.html:100–103` (2013–2017 U.S. 10-year Treasury par yields stayed between `1.37%` and `3.04%` across 1,000 trading days).
  * `docs/questions/sovereign-payment-capacity/index.html:280` (conclusion concedes: *"It does not establish that unrestricted Treasury financing was available in 2011, that a specific rescue would be enacted, or the true probability of the crisis Romney described."*).
* **Problem:** The web page's title and hero headline promise a causal explanation of *why* the United States did not hit a Greece-like financing wall during Obama's second term. None of the three pieces of evidence presented on the page actually establishes that "why":
  1. The Lean proofs (`SovereignPaymentCapacity.lean` and `Liquidity.lean`) prove only that *if* a Treasury has timely, unrestricted access to central bank credit, losing bond buyers cannot force nominal default—a rule the page explicitly admits was *not* in force in 2011 (`:36`).
  2. The 2011 Daily Treasury Statement stress test actually shows the *opposite* under fixed 2011 rules: if all buyers vanished and nothing replaced them, the TGA would go negative on 56 of 241 days.
  3. The 2013–2017 yield chart (`1.37%`–`3.04%`) documents only *that* a yield crisis did not occur, not *why* it did not occur.
  As a result, the page establishes that a *necessary* Greece-like default does not follow from debt alone for a currency issuer that can change its rules, but it never explains the actual 2011–2017 mechanism that prevented a financing wall.
* **Fix:** Either (a) add a dedicated institutional section explaining what *actually* protected U.S. Treasury financing under 2011 law (see Finding 2), or (b) retitle the page so the headline matches what is actually proved (e.g., *"Why a Currency Issuer Does Not Face Greece's Financing Wall"* paired with the actual U.S. institutional mechanism).

---

### Finding 2 — Stipulated direct central bank access vs. what actually protected the U.S. under 2011 law

* **Severity:** High
* **Classification:** **Verified** (statutory/institutional records checked against `R_20111213_3.pdf`, `DTS_20111215.pdf`, `Federal Reserve Act §14(b)`, NY Fed Primary Dealer Operating Policy, `31 CFR Part 356`); **Inferred** (relative causal weights of each protective channel in 2011–2017)
* **Evidence:**
  * `docs/questions/sovereign-payment-capacity/index.html:32–37, 270` (mentions only Federal Reserve Act §14 and Art. 123 TFEU; omits secondary-market QE/Operation Twist, SOMA rollovers, primary dealer bidding expectations, `31 CFR Part 356`, and Congressional unilateral authority over §14(b) and `31 U.S.C. §3101`).
  * `papers/sovereign-payment-capacity-note/manuscript.md:110, 120` (notes 1981 expiration of §14(b) direct purchases and cites Dec 13, 2011 auction `R_20111213_3.pdf`, yet overlooks two decisive institutional facts printed on the very same auction sheet: `$46.192B` in primary dealer tenders and `$768.6M` in SOMA noncompetitive rollover).
  * `investigations/012-own-currency-payment-capacity/audits/institutional-audit.md:11, 29–35` (covers §14(b) 1981 expiration, SOMA rollovers, and `31 U.S.C. §3101`, but does not analyze primary dealer pro-rata bidding expectations or Fed secondary-market backstopping in 2011).
  * `investigations/012-own-currency-payment-capacity/rollover-v1/audits/mathematical-audit.md:45` (defers auction/dealer mechanics to `institutional-audit.md`, which was never written).
* **Problem:** The Lean proofs in `SovereignPaymentCapacity.lean` and `Liquidity.lean` stipulate immediate, unrestricted direct central bank advances to the Treasury (`cap = ∞`). Under **2011 U.S. law**, that standing facility **did not exist**: Federal Reserve Act §14(b) (`12 U.S.C. §355`) restricted Reserve Bank purchases of direct U.S. obligations to the *open market* (the temporary `$5B` direct-purchase exception expired in June 1981), and Treasury operated under the statutory debt ceiling (`31 U.S.C. §3101`). Leaving a gap between the stipulated proof and 2011 law invites the obvious objection: *"If the U.S. didn't have unlimited direct advances in 2011, what actually protected it?"*
  Under 2011 law, five concrete institutional mechanisms—none available unilaterally to Greece—protected U.S. dollar payment capacity:
  1. **Unrestricted Fed secondary-market authority (`12 U.S.C. §355`) and active balance-sheet support:** The Federal Reserve had unlimited statutory authority to purchase Treasury securities in the open market and actively exercised it (QE1, QE2 through June 2011, the `$400B` Maturity Extension Program / "Operation Twist" announced Sept 21, 2011, and QE3 in Sept 2012), plus automatic noncompetitive **SOMA rollovers** at Treasury auctions (`$768,556,600` on Dec 13, 2011 alone, verified in `R_20111213_3.pdf`).
  2. **Primary dealer pro-rata bidding expectations backed by Fed liquidity:** Under the NY Fed's *Operating Policy on Administration of Relationships with Primary Dealers* (revised Jan 11, 2010), the **21 primary dealers** active in December 2011 were expected to bid in *every* Treasury auction for at least their pro-rata share (`1/21` each, summing to 100% of the offering) at reasonably competitive prices, supported by Fed repo/discount-window/clearing liquidity. On Dec 13, 2011 (`R_20111213_3.pdf`), primary dealers alone tendered **$46.192 billion**—more than **2.2×** the `$21.0B` offering.
  3. **Unilateral domestic legislative sovereignty (no external treaty veto):** Unlike Greece (bound by TFEU Art. 123, requiring unanimity of all EU Member States to amend), Congress held unilateral domestic authority to amend both `31 U.S.C. §3101` (exercised in the Budget Control Act of Aug 2, 2011, and subsequent suspensions) and `12 U.S.C. §355` (as it had done repeatedly from 1942 to 1981). Treasury also possessed statutory extraordinary cash-management measures (`5 U.S.C. §8348`, `§8438`).
  4. **Floating, non-convertible dollar + Fed policy-rate anchor (`0–0.25%`) + global safe-haven demand:** With no gold or foreign-currency conversion peg and a `0–0.25%` federal funds target (FOMC Dec 13, 2011), U.S. Treasury yields remained anchored by expectations of Fed policy—even falling after the August 2011 S&P downgrade.
  5. **Uniform-price Treasury auction architecture (`31 CFR Part 356`):** Competitive yield-schedule bidding and Treasury's broad award/rejection authority (`§356.33`) prevent the fixed-price take-it-or-leave-it failure trap modeled in the rollover games.
* **Fix:** Explicitly separate the *stipulated counterfactual* (unlimited direct advances) from the *actual 2011 U.S. legal architecture* (secondary-market §14(b) authority + SOMA rollovers + 21 primary dealer pro-rata expectations + unilateral Congressional authority + floating USD) on the web page, in `manuscript.md`, and in the unfinished `rollover-v1/audits/institutional-audit.md`.

---

### Finding 3 — Lean verification audit: compilation passes, but several theorems are true only by construction and narrower than prose claims

* **Severity:** High
* **Classification:** **Verified** (all 7 Lean files freshly compiled in Lean 4.31.0 with `-DwarningAsError=true` in isolated temp dirs; axiom lists and grep for forbidden tokens independently confirmed)
* **Evidence (Independent Lean Execution):**
  * All 7 Lean files compiled cleanly with zero warnings, zero `sorry`, zero `admit`, zero `axiom`/`unsafe`/`opaque`/`native_decide`, and only standard Lean foundational axioms (`propext`, `Classical.choice`, `Quot.sound`):
    * `SovereignPaymentCapacity.lean` (1 theorem: `sequence`)
    * `papers/sovereign-payment-capacity-note/replication/Liquidity.lean` (9 theorems: `draws`, `prefixes`, `total_mono`, `minimum`, `bridge`, `decisive`, `window`, `once`, `splitDates`)
    * `investigations/012-own-currency-payment-capacity/verification/lean/Capacity.lean` (14 theorems)
    * `investigations/012-own-currency-payment-capacity/verification/lean/Journal.lean` (4 theorems)
    * `investigations/012-own-currency-payment-capacity/verification/lean/RuleChange.lean` (12 theorems; Revision 2 by Gemini Neon)
    * `prompts/rollover-pilot/Rollover.lean` (7 theorems)
    * `investigations/012-own-currency-payment-capacity/rollover-v1/verification/lean/Strategic.lean` (19 theorems)
* **Problems (Theorem-vs-Prose Gaps & True-by-Construction Results):**
  1. **`SovereignPaymentCapacity.lean:10–20` (`sequence`) — True purely by construction (arithmetic tautology):** `Executes` hardcodes `bill t ≤ cash + bid t + (bill t - (cash + bid t))` over `Nat`. Because `a ≤ b + (a - b)` holds identically for all natural numbers `a, b`, `sequence` is proved in one `omega` call. It verifies no institutional claim; it merely verifies that adding `max(0, shortfall)` covers `shortfall`. Presenting this on `docs/questions/sovereign-payment-capacity/index.html:272–273` alongside the headline *"Why didn't America hit the Greece-like wall?"* overstates its economic content.
  2. **`Liquidity.lean:17–20, 72–95` (`minimum`, `decisive`) — Unlimited access is not even a theorem:** `feasible` quantifies over a finite `Nat` cap `cap`. The prose claim (*"With unrestricted timely access, both finite minima can be met"*, `docs/questions/sovereign-payment-capacity/index.html:116`) is a trivial corollary of choosing `cap := max (need b1 r1 c n) (need b0 r0 c n)`. Advances carry zero repayment and zero interest inside the horizon unless manually baked into `b`, and the cumulative cap never replenishes.
  3. **`Capacity.lean:62–64, 133–141` (`issues`, `competing`, `foresight`) and `Journal.lean:38–44` (`noCommonLimit`, `rollover`) — Tautologies dressed in economic names:**
     * `Capacity.issues` holds for *all* `r : Rules` purely because `Step.issue` has no guard.
     * `Capacity.competing` proves `60 ≤ 100 ∧ ¬(60 + 60 ≤ 100)`.
     * `Capacity.foresight` proves `¬(∃ x : Bool, ∀ y : Bool, x = y)` — a 3-line Boolean logic fact detached from any economic state space.
     * `Journal.noCommonLimit` proves `Nat` has no upper bound; `Journal.rollover` proves `t ≤ t+1 ∧ (t+1)-t = 1 ∧ (t+1)-t-1 = 0 ∧ t < t+1` (`by omega`).
  4. **`Strategic.lean:100–111` (`willing`, `sequential`) — Missing game structure & unused hypotheses:**
     * `Strategic.willing` (`o*d < a*u + (d-a)*l ↔ (o-l)*d < a*(u-l)`) marks `_d : 0 < d`, `_a : 0 ≤ a`, `_p : a ≤ d` with underscores because they are **never used** in the proof—it is unconditional integer ring algebra!
     * `Strategic.sequential` (`(ask k a v (bank c b) = true ∧ bank c b = true) ↔ c < b ∧ k+a < v`) defines `bank c b := decide (c < b)` and `ask k a b yes := decide (k + (if yes then a else b) < b)`, then unfolds `decide`. There is no sequential game tree, no investors, no strategy profile, and no subgame-perfect equilibrium formalized in Lean (despite `rollover-v1/audits/mathematical-audit.md:61–62` citing `[Lean optimal, agenda and sequential]` in a paragraph concluding *"form a subgame-perfect equilibrium"*).
  5. **`Strategic.lean:15–24, 153–163` (`Market`, `cutoff`, `unique`, `badExists`) — Narrower than prose claims:** Every equilibrium theorem requires `ordered m` (`down i < safe i < up i`), binary `{out, fixed bid}` actions, a certain residual facility (`q = 1`), and pure strategies only. None of the prose extensions in `mathematical-audit.md` (mixed strategies, refunds, dispersion limit, Bayesian signals, multi-gate sequential vetoes, or competitive pricing feedback) are formally verified in Lean.
  6. **`Strategic.lean:1–231` omits `#print axioms` in the source file:** Unlike `Capacity.lean`, `Journal.lean`, `RuleChange.lean`, and `Rollover.lean`, `Strategic.lean` contains no `#print axioms` declarations; axiom checking happens only when `formal.sh:9` mutates a copy via `awk`. Running `lean Strategic.lean` directly does not emit axiom checks, violating the transparency norm in `AGENTS.md` §8.1.
  7. **`Rollover.lean:77–78` (`strict_bid`):** Allows `d = 0` algebraically (`40*0 < 44*0 + 20*0 ↔ 5*0 < 6*0`, both false), and only checks one hardcoded numeric triple `(20, 40, 44)`.
* **Fix:** Explicitly label tautological/arithmetic helper lemmas (`SovereignPaymentCapacity.sequence`, `Capacity.competing`, `Capacity.foresight`, `Journal.rollover`, `Strategic.willing`, `Strategic.sequential`) as algebraic identities rather than economic theorems; add `#print axioms` directly to `Strategic.lean`; clearly separate Lean-verified pure-strategy results from written analytical extensions in every prose summary.

---

### Finding 4 — Rollover game fragility: small investors, refunds, primary dealer bidding expectations, and UI accounting bug

* **Severity:** High
* **Classification:** **Verified** (reproduced independently in Python and Node against `Rollover.lean`, `Strategic.lean`, `game.py`, `model.js`, and `lab.js`; NY Fed Primary Dealer Operating Policy and `31 CFR Part 356` verified)
* **Evidence:**
  * `prompts/rollover-pilot/Rollover.lean:72–78`, `investigations/012-own-currency-payment-capacity/rollover-v1/verification/lean/Strategic.lean:153–163`
  * `investigations/012-own-currency-payment-capacity/rollover-v1/audits/mathematical-audit.md:37, 43–45`
  * `investigations/012-own-currency-payment-capacity/rollover-v1/verification/python/game.py:7–19, 34–37, 45–48`
  * `investigations/012-own-currency-payment-capacity/rollover-v1/website/model.js:4–16` and `lab.js:11–13, 34, 41, 46–52`
* **Problems:**
  1. **Small investors destroy "partial backstop sufficiency" (P4):** Under `Strategic.cutoff`, eliminating the refusal equilibrium requires `K ≥ K* = max(0, G - max_i x_i)`. With `G = A = 80`:
     * `n = 2` (pilot default): `K* = 40` (**50.0%** of gap)
     * `n = 10`: `K* = 72` (**90.0%** of gap)
     * `n = 21` (number of U.S. primary dealers in Dec 2011): `K* = 76.19` (**95.24%** of gap)
     * `n = 100`: `K* = 79.2` (**99.0%** of gap)
     * As `max_i x_i → 0`, `K* → G` (**100%**).
     Although Codex acknowledges this formula in `mathematical-audit.md:37` and Experiment 4 (`lab.js:68–76`), the website headline and Experiment 2 (`lab.js:11, 40–45`, *"What changes at 40?"*) still feature the `K = 40` partial-backstop result as the centerpiece—even though it is strictly a **two-large-bidder artifact** that disappears in realistic sovereign bond markets unless a syndicate or anchor bidder can unilaterally cover a large fraction of the auction.
  2. **Refunded failed auctions eliminate strict refusal AND collapse the `5/6` credibility threshold to `q > 0`:**
     * In `Rollover.lean` and `Strategic.lean`, strict refusal (`NE m noneIn`) depends entirely on the artificial assumption `down i < safe i` (a lone bidder hands over `40` on a failed auction and suffers an immediate 50% loss to `20`). Under realistic sovereign auction cancellation/refund rules (`D = O`, i.e., `refund = True`), **`Strategic.lean` proves nothing** because `ordered m` fails.
     * Independently tested with `game.py`'s exact payoff function: with `refund = True`, bidding **weakly dominates** abstaining for every investor whenever `U > O`. Below `K*`, not only `noneIn` but *all* partial-bid profiles where no single additional bidder can tip the auction become weak Nash equilibria (e.g., for `n = 3, G = 120, K = 0, refund = True`: `(0,0,0)`, `(1,0,0)`, `(0,1,0)`, and `(0,0,1)` are all weak NEs while `(1,1,1)` is the unique strict NE).
     * **Credibility threshold collapse:** With `refund = True`, `n = 2, G = 80, K = 40`, even a **1% chance of timely rescue (`p = 1/100`)** makes `margin(1) = 0.01 × (110 − 100) > 0`, eliminating `(0,0)` completely and leaving `(1,1)` as the unique strict NE (verified in both Python and `model.js`!). Yet Experiment 3 (`lab.js:12, 46–52`, *"Credibility"*) hardcodes `lo = 50` with **no refund toggle** and asserts *"Strict entry requires more than 5/6, or about 83.33%."*
  3. **Primary dealer bidding expectations contradict the binary quantity-refusal game:** Under the NY Fed's *Operating Policy on Administration of Relationships with Primary Dealers* (effective Jan 11, 2010), each of the 21 primary dealers in 2011 was expected to bid in *every* U.S. Treasury auction for at least its **pro-rata share** at **reasonably competitive prices**. In a market with pro-rata dealer bidding expectations (and `31 CFR Part 356` competitive yield schedules), an empty order book (`noneIn`) is ruled out by counterparty obligations; investor stress manifests in **higher yields / wider auction tails**, not binary quantity refusal. `rollover-v1/audits/mathematical-audit.md:45` admits *"Competitive price schedules, issuer discretion and dealer financing require a separate game. See [rules](institutional-audit.md)"*—which was never written.
  4. **UI accounting error on failed indivisible bills (`rollover-v1/website/lab.js:34, 41`):** In Experiment 1 (`auction`) and Experiment 2 (`unused`), when the bill of `100` fails (e.g., `cash = 20, j = 1 bid of 40, k = 0, refund = false`), `lab.js:34,41` displays `Still due: 40` and fills the bar with `Cash 20 + Bids 40 + Gap 40`. That contradicts `rollover-v1/verification/python/books.py` (which leaves TGA at `60` and the full indivisible `100` bill unpaid: `MISS, due still outstanding`) and `Capacity.lean` (`openClaim = true`). `r.short` is the **funding shortfall**, *not* the amount still due to the payee when an indivisible bill fails.
* **Fix:** (a) Add a `refund` toggle to Experiment 3 (`delay`) and explicitly display how refunds collapse `τ` from `5/6` to `0`; (b) elevate the dispersion limit (`K* → G`) so Experiment 2 does not oversell partial backstops; (c) write the missing `institutional-audit.md` modeling `31 CFR Part 356` and NY Fed primary dealer pro-rata bidding expectations (price/yield margins rather than binary refusal); (d) relabel `Still due` in `lab.js:34,41` to `Funding shortfall` (and report `Unpaid bill: 100` on a miss).

---

### Finding 5 — OMT event study misstates August 2, 2012 and omits July 26, 2012 relative to ECB Working Paper 1707

* **Severity:** Critical
* **Classification:** **Verified** (direct comparison of `rollover-v1/verification/python/events.py`, `rollover-v1/verification/logs/events.log`, and `rollover-v1/data/events.csv` against primary PDF `ecbwp1707.pdf`, Altavilla, Giannone & Lenza, August 2014, Table 1, p. 7 & Table 2, p. 8)
* **Evidence:**
  * `investigations/012-own-currency-payment-capacity/rollover-v1/verification/python/events.py:10–28`
  * `investigations/012-own-currency-payment-capacity/rollover-v1/verification/logs/events.log:1–74`
  * `investigations/012-own-currency-payment-capacity/rollover-v1/data/events.csv` (93 ECB Governing Council meeting dates; `2012-07-26` absent)
  * `investigations/012-own-currency-payment-capacity/rollover-v1/website/lab.js:87–88` ("Inside the ECB meetings" table)
  * Primary source: Carlo Altavilla, Domenico Giannone & Michele Lenza, *"The Financial and Macroeconomic Effects of OMT Announcements,"* ECB Working Paper No. 1707 (August 2014), Table 1 (p. 7) and Table 2 (p. 8).
* **Problem:** Codex's event study (`events.py`) pulls only the Euro Area Monetary Policy Event-Study Database (`EA-MPD`), which measures narrow intraday Governing Council meeting windows (`release`, `conference`, `combined`) and excludes non-meeting speeches. Comparing August 2, 2012 and cumulative OMT announcements against ECB Working Paper 1707 Table 1 reveals a **sign flip on August 2 (2-year yields)** and an **order-of-magnitude understatement of total OMT announcement effects**:

| Event / Window | IT 2Y (bp) | ES 2Y (bp) | DE 2Y (bp) | IT 10Y (bp) | ES 10Y (bp) | DE 10Y (bp) |
|---|---:|---:|---:|---:|---:|---:|
| **Aug 2, 2012 — Codex EA-MPD `release`** | −0.20 | +0.20 | +3.55 | −0.80 | −0.70 | +2.90 |
| **Aug 2, 2012 — Codex EA-MPD `conference`** | **+22.45** | **+13.15** | −1.40 | **+38.00** | **+30.95** | −8.55 |
| **Aug 2, 2012 — Codex EA-MPD `combined`** | **+19.15** | **+12.50** | +1.30 | **+35.50** | **+29.30** | −4.70 |
| **Aug 2, 2012 — WP 1707 1-day (`02/08`, Classical)** | **−8** | **−17** | −2 | +33 | +28 | −8 |
| **Aug 2, 2012 — WP 1707 1-day (`02/08`, Controlled)** | **−7** | **−17** | −2 | +34 | +28 | −8 |
| **Aug 2–3, 2012 — WP 1707 2-day (`02/08+03/08`, Classical)** | **−69** (`−8−61`) | **−87** (`−17−70`) | +3 (`−2+5`) | +13 (`+33−20`) | +28 (`+28+0`) | +2 (`−8+10`) |
| **Aug 2–3, 2012 — WP 1707 2-day (`02/08+03/08`, Controlled)** | **−69** (`−7−62`) | **−88** (`−17−71`) | +3 (`−2+5`) | +13 (`+34−21`) | +27 (`+28−1`) | +1 (`−8+9`) |
| **Sep 6, 2012 — Codex EA-MPD `combined`** | −23.45 | −18.90 | +0.90 | −11.00 | −16.00 | +3.30 |
| **Sep 6–7, 2012 — WP 1707 2-day (`06/09+07/09`, Classical)** | −24 (`−12−12`) | −27 (`0−27`) | +5 (`+4+1`) | −44 (`−21−23`) | −77 (`−40−37`) | +11 (`+8+3`) |
| **Jul 26–27, 2012 — WP 1707 2-day (`26/07+27/07`, Classical)** | **−107** (`−83−24`) | **−120** (`−77−43`) | +1 (`0+1`) | −52 (`−40−12`) | −66 (`−42−24`) | +11 (`+4+7`) |
| **Codex 2-meeting EA-MPD sum (`02/08 + 06/09`)** | **−4.30** | **−6.40** | +2.20 | **+24.50** | **+13.30** | −1.40 |
| **WP 1707 3-event 2-day Total (Classical)** | **−199\*\*\*** | **−234\*\*\*** | +8 | **−82\*\*\*** | **−115\*\*\*** | +23\* |
| **WP 1707 3-event 2-day Total (Controlled)** | **−175\*\*\*** | **−209\*\*\*** | +7 | **−69\*\*\*** | **−97\*\*\*** | +23\* |

  *Why the discrepancy occurs:* During the August 2 press conference itself, markets initially sold off because Draghi did not announce immediate bond purchases and acknowledged Bundesbank opposition—producing the worst intraday IT/ES spread widening of all 93 ECB meetings in EA-MPD (`+14.525 bp` on 2Y, `+37.10 bp` on 10Y, rank 93/93). However, by the daily close on August 2 and across August 3 (WP 1707's 2-day window, specifically chosen by Altavilla et al. to capture delayed absorption in illiquid crisis markets), **2-year yields plunged −69 bp (IT) and −87 bp (ES)** as markets priced in the Governing Council's mandate to design outright purchases targeting the short end (1–3 years), while 10-year yields remained net positive (`+13 bp` IT, `+28 bp` ES) because OMT targeted short maturities. Moreover, excluding July 26 ("whatever it takes") omits **more than half** of the total 2-year OMT drop (`−107/−199 bp` for Italy, `−120/−234 bp` for Spain). Displaying only the two intraday EA-MPD meetings on `rollover-v1/website/lab.js:87` without the 2-day window or July 26 gives a severely distorted picture of OMT's market impact.
* **Fix:** Report **both** the narrow intraday meeting window (EA-MPD) **and** the 1-day/2-day daily windows (matching ECB WP 1707 Table 1, including July 26–27, August 2–3, and September 6–7, Classical and Controlled) in `events.py`, the unfinished `empirical-audit.md`, and Experiment 5 on `rollover-v1/website/lab.js`. Explain explicitly why the August 2 intraday reaction reversed on 2-year bonds by August 3.

---

### Finding 6 — Numerical contradiction in manuscript stress test (`28` vs. `32`) and broken Investigation 012 validation gate

* **Severity:** High
* **Classification:** **Verified** (direct rerun of `papers/sovereign-payment-capacity-note/replication/check.py`, `investigations/012-own-currency-payment-capacity/verification/`, `rollover-v1/verification/`, and Node execution of website JS)
* **Evidence:**
  * `papers/sovereign-payment-capacity-note/manuscript.md:124`: *"Even a $50 billion facility available in full at the start of each separate experiment would have left **28** of the 241 daily gaps uncovered at full removal."*
  * `papers/sovereign-payment-capacity-note/replication/verification.log:23` and fresh rerun of `check.py`: `At cap 50000 number of day-end deficits exceeding cap 32` (**32**, not 28!).
  * `investigations/012-own-currency-payment-capacity/verification/tests/validate.py:17, 36–41`: Fresh rerun fails with `AssertionError` on `assert Path('SHA256SUMS').read_text()==inventory()` because untracked `rollover-v1/` files sit inside `investigations/012-own-currency-payment-capacity/`. Even if `SHA256SUMS` were regenerated, `validate.py:36–41` checks every local link in `.md`/`.html` files and would fail on `rollover-v1`'s 5 broken links (`audits/mathematical-audit.md:45`, `website/index.html:9,19`).
  * `investigations/012-own-currency-payment-capacity/rollover-v1/verification/python/events.py:53`: Mutates `website/history.js` in place whenever executed rather than supporting a read-only check flag.
* **Problem:**
  1. `manuscript.md:124` misreports the `$50B`-cap full-removal failure count as **28** instead of **32** (evidently confusing it with the `28` negative closes at *50% share removal* with `$0` cap in Table 2).
  2. Investigation 012's top-level integrity test (`validate.py`) is currently **broken** by the unfinished `rollover-v1/` directory nested inside it, and repo root `website/index.html:18` links users directly into `rollover-v1/website/index.html` with 4 dead links.
* **Fix:** Correct `28` → `32` in `papers/sovereign-payment-capacity-note/manuscript.md:124` (and regenerate `.docx`/`.pdf` if published); exclude unfinished `rollover-v1/` from `012`'s `SHA256SUMS` (or finish `rollover-v1/` and give it its own manifest/checksums); remove or mark as draft the link to `rollover-v1/website/index.html` in `website/index.html:18` until `rollover-v1` is completed; make `events.py` take an `--emit` flag like `012/verification/python/accounts.py`.

---

### Finding 7 — Source verification: missing May 17, 2012 Romney transcript, truncated Dec 20, 2011 excerpt, premise violation, and missing `rollover-v1` data provenance

* **Severity:** High
* **Classification:** **Verified** (direct inspection of `mosler_20111221.html`, `motherjones_20120517.html`, `romney_20111104.html`, `DTS_20110331.pdf`, `DTS_20111215.pdf`, `R_20111213_3.pdf`, `irishtimes_italy.html`, `ecbwp1707.pdf`, and `rollover-v1/data/retrieval.txt`)
* **Evidence:**
  * `docs/questions/sovereign-payment-capacity/index.html:23, 280, 285`
  * `papers/sovereign-payment-capacity-note/manuscript.md:15–17, 128, 140`
  * `investigations/012-own-currency-payment-capacity/sources.md:55` and `investigation-011-implications.md:7, 9, 16, 18`
  * `investigations/012-own-currency-payment-capacity/rollover-v1/data/retrieval.txt:1–5`, `auctions.csv:1–4`, `operations.csv:1–9`
* **Problems:**
  1. **Romney's May 17, 2012 remarks completely omitted — directly contradicting website/manuscript disclaimers:** Neither `012/sources.md`, `investigation-011-implications.md`, `manuscript.md`, nor `docs/questions/sovereign-payment-capacity/index.html` cites Romney's verbatim recorded **May 17, 2012** Boca Raton fundraiser remarks (*Mother Jones* full transcript, verified directly). Instead, `docs/questions/sovereign-payment-capacity/index.html:280` asserts: *"The original quotation does not specify failed bond sales; this is an examination of the financing mechanism suggested by the analogy, not a claim about Romney's unexpressed beliefs."* On May 17, 2012, Romney **explicitly** stated on tape:
     > *"the former head of Goldman Sachs, John Whitehead, was also the former head of the New York Federal Reserve. And I met with him, and he said as soon as the Fed stops buying all the debt that we’re issuing—which they’ve been doing, the Fed’s buying like three-quarters of the debt that America issues. He said, once that’s over, he said **we’re going to have a failed Treasury auction, interest rates are going to have to go up**. We’re living in this borrowed fantasy world, where the government keeps on borrowing money. You know, we borrow this extra trillion a year, we wonder who’s loaning us the trillion? The Chinese aren’t loaning us anymore. The Russians aren’t loaning it to us anymore. So who’s giving us the trillion? And the answer is we’re just making it up. The Federal Reserve is just taking it and saying, 'Here, we’re giving it.' It’s just made up money, and this does not augur well for our economic future."*
     And in the immediately preceding/following exchange, Romney endorsed an audience member's *"voting to bankrupt the United States"* (*"bankruptcy usually concentrates the mind"*) and pointed to *"Greece... France and Italy and Spain."* This primary verbatim record directly documents Romney treating the U.S. as a currency user facing a failed Treasury auction and national bankruptcy—making the web page's agnostic disclaimer factually outdated.
  2. **Softening/recasting of Romney's currency-user warning (violates user premise):** Across `docs/questions/sovereign-payment-capacity/index.html:280`, `manuscript.md:17, 128`, and `investigation-011-implications.md:7, 9, 16, 18`, Codex repeatedly hedges Romney's warning into a vague *"probabilistic warning"* about *"refinancing costs"*, *"a spread shock, political impasse or banking crisis"*, or *"an unspecified probability"* whose non-occurrence cannot judge the forecast. Under the user's explicit premise (and corroborated by both the Nov 4, 2011 *"no nation big enough to bail us out"* speech and the May 17, 2012 Boca Raton transcript), Romney's warning treated the U.S. as a currency user like Greece.
  3. **Dec 20, 2011 source relies solely on a truncated secondary blog excerpt:** All citations to Justin Sink's Dec 20, 2011 *The Hill* report of the Dec 19, 2011 Bill O'Reilly interview point only to Warren Mosler's Dec 21, 2011 blog post (`moslereconomics.com`), which reproduces only three paragraphs without linking to the original article. (The original `thehill.com/blogs/blog-briefing-room/news/200563-...` URL returned HTTP 404 when tested, and no uncut Fox News transcript was located; Codex's note that the full interview was not authenticated is verified, though citing Mosler's excerpt should explicitly note it is a truncated reprint.)
  4. **Missing provenance in `rollover-v1/data/retrieval.txt`:** `retrieval.txt` records SHA-256 hashes and URLs only for the 4 Eurostat tables and ECB `Dataset_EA-MPD.xlsx`. It provides **zero source URLs, retrieval dates, or hashes** for `rollover-v1/data/auctions.csv` (3 Italian MEF BTP auctions) and `rollover-v1/data/operations.csv` (ECB SMP holdings & 3-year LTRO allotments). Independent checks verified the ECB SMP totals (`€218.0B`: IT `102.8`, ES `44.3`, EL `33.9`, PT `22.8`, IE `14.2`), the two 3-year LTROs (`€489.2B` and `€529.5B`), and `IT0004848831` (Sept 27, 2012 10Y BTP: `5.24%`, `102.50`, `€3,901.035M` bid / `€2,927.035M` allotted). The other two rows of `auctions.csv` (`IT0004840788` Sept 13, 2012 reopening and `IT0004820426` Sept 27, 2012 5Y) could **not** be independently confirmed from original MEF press releases in this review and remain unverified pending source URLs.
* **Fix:** Add the verbatim May 17, 2012 *Mother Jones* Boca Raton transcript to `sources.md` and the web page; remove the inaccurate disclaimer that Romney never specified failed bond sales and remove the recasting of his currency-user warning into an indeterminate spread/impasse forecast; add primary MEF and ECB provenance URLs and hashes to `rollover-v1/data/retrieval.txt` and `sources.md`.

---

## Verification Scope, What Could Not Be Run, and Verified vs. Inferred Boundary

### Commands & Checks Successfully Executed (Read-Only / Isolated Temp Copies)
* **Lean 4.31.0 (`-DwarningAsError=true`):** Compiled and printed transitive axioms for all 66 theorems across `SovereignPaymentCapacity.lean` (1), `Liquidity.lean` (9), `Capacity.lean` (14), `Journal.lean` (4), `RuleChange.lean` (12), `Rollover.lean` (7), and `Strategic.lean` (19, compiled with 021 dependencies `Sequencing`, `Consolidation`, `Interest`, `MultiBankAndCommercialSettlement`, `Review`, `History`). Zero `sorry`/`admit`/custom axioms.
* **Python & Node reruns:**
  * `papers/sovereign-payment-capacity-note/replication/check.py` — **PASSED** (all 241 daily DTS rows, Table 2 aggregates, 108,000 schedule/maturity checks, 1,000 10-year yield rows, Dec 13 auction settlement `$20,996,806,381.11`, and `$50B`-cap deficit count = **32**).
  * `docs/questions/sovereign-payment-capacity/index.html` pure JS functions (`minCredit`, `singlePayment`, `pairedOutcome`, `maturityPaths`, `stressData`) — **PASSED** in Node; match `check.py` and Table 2.
  * `investigations/012-own-currency-payment-capacity`: `accounts.py`, `check.py`, `supplement.py`, `site.cjs` — **PASSED**; `validate.py` — **FAILED** (`AssertionError` on `SHA256SUMS` due to `rollover-v1/`).
  * `rollover-v1` (in temp copy): `game.py`, `books.py`, `events.py`, `models.js` — **PASSED** (20,280 heterogeneous strict games, 2,048 browser fixtures, byte-for-byte match to `website/history.js`).
* **Primary sources directly fetched and inspected:** `ecbwp1707.pdf`, `DTS_20110331.pdf`, `DTS_20111215.pdf`, `R_20111213_3.pdf`, `mosler_20111221.html`, `motherjones_20120517.html`, `romney_20111104.html`, `irishtimes_italy.html`.

### What Could Not Be Run or Directly Accessed (Reported Explicitly, Not Guessed)
* **Headless Chrome layout/DOM tests** (`012/verification/tests/browser.py` and `rollover-v1/verification/tests/browser.js`): Not re-executed here (browser logic checked via Node on extracted pure model functions and `site.cjs`/`models.js`).
* **Original *The Hill* URL (Dec 20, 2011)** (`thehill.com/blogs/blog-briefing-room/news/200563-...`): Returned HTTP 404; checked via Warren Mosler's Dec 21, 2011 reprint and web search corroboration.
* **NY Fed Jan 11, 2010 Primary Dealer Operating Policy PDF** (`newyorkfed.org/medialibrary/media/markets/prdealers_policies_100111.pdf`): Returned an HTML error page instead of a PDF; pro-rata and reasonably competitive bidding language and the Dec 2011 count of 21 primary dealers were verified via NY Fed web search results rather than direct PDF extraction.
* **Two Italian MEF auction rows in `rollover-v1/data/auctions.csv`** (`IT0004840788` Sept 13, 2012 reopening; `IT0004820426` Sept 27, 2012 5Y): Original MEF PDFs were not retrieved; their exact figures remain unverified.
* **Live online re-download of Eurostat / EA-MPD raw archives** (`rollover-v1/verification/python/extract.py`): Not re-downloaded; `events.py` and `models.js` were verified against the saved `events.csv` and `macro.csv`.

### Separation of Verified Facts vs. Inferences
* **Verified:** All Lean compilation outputs and axiom lists; the `28` vs. `32` discrepancy in `manuscript.md:124`; `validate.py` failure and the 5 broken links in `rollover-v1/`; the exact numbers in `DTS_20110331.pdf`, `DTS_20111215.pdf`, `R_20111213_3.pdf`, `irishtimes_italy.html`, `romney_20111104.html`, `mosler_20111221.html`, `motherjones_20120517.html`, and `ecbwp1707.pdf` Table 1 & Table 2; the exact behavior of `game.py`/`model.js` under small `x_i` (`n = 21` → `K* = 95.24%`) and refunds (`p = 1%` collapses refusal); the `Still due` UI mislabeling in `lab.js:34,41`; and the exact inventory of missing `rollover-v1/` deliverables.
* **Inferred:** The relative causal weight of each 2011 U.S. institutional protection (secondary-market Fed QE/Twist, primary dealer pro-rata expectations, unilateral Congressional statutory control, floating USD/safe-haven demand) in keeping 2013–2017 Treasury yields at 1.37%–3.04%; and the probable cause of the `28` vs. `32` error in `manuscript.md:124` (confusion with Table 2's 50%-share count of `28`).

---

## What Holds Up

Despite the flaws above, substantial pieces of the repository are solid and worth keeping:

1. **Core Investigation 012 accounting and institutional distinctions (`Capacity.lean`, `Journal.lean`, `RuleChange.lean`, `accounts.py`, `audits/accounting-audit.md`):**
   * Separating *central bank reserve issuance for commercial banks* from *Treasury spendable cash access* (`Capacity.blocked`, `Capacity.timing`, `Capacity.lostDecision`) is mathematically sound, cleanly formalized, and genuinely informative against naive balance-sheet consolidation.
   * The double-entry bookkeeping model (`accounts.py`, `Journal.lean`, `RuleChange.cappedBooks`, `rollover-v1/verification/python/books.py`) is fully balanced, reproducible, and verified across all 8 settlement histories and rollover branches.
   * `RuleChange.lean` (Revision 2) cleanly formalizes external vetoes vs. domestic statute caps (`fewerVetoes`, `vetoMatters`, `vetoWitness`, `notSufficient`, `notNecessary`, `capBinds`, `execute_iff_canPay`) with transparent assumptions in `translation-ledger.md`.
2. **Stress-test data extraction and Table 2 arithmetic (`papers/sovereign-payment-capacity-note/replication/check.py` & `docs/questions/sovereign-payment-capacity/index.html`):**
   * Every number in Table 2 (`0, 9, 28, 44, 56` negative closes; medians `$5.95B, $20.69B, $36.86B, $56.84B`; maxima `$0.00B, $13.61B, $41.89B, $72.66B, $110.10B`), the peak day (`2011-03-31`, `$110.096B`), the Dec 15, 2011 figures (`$25.651B` open, `$106.625B` close, `$192.882B` issues, `−$86.257B` full-removal close, `≈$20.997B` Dec 13 note settlement, `≈$85.628B` single-auction residual), the 1,000 daily 10-year Treasury par yields (`1.37%`–`3.04%`), and the Nov 2011 Italian 10-year auction benchmark (`7.56%`) all check out verbatim against primary records.
   * The interactive JavaScript calculators in `docs/questions/sovereign-payment-capacity/index.html` (`minCredit`, `singlePayment`, `pairedOutcome`, `maturityPaths`) and `investigations/012-own-currency-payment-capacity/website/experiments.js` reproduce the underlying finite-schedule and maturity theorems accurately (including the Table 1 maturity counterexample where issuing a 60→65 bond raises minimum credit from 80 to 85 when later tax receipts fail).
3. **Finite-game mechanics inside their stated domain (`Rollover.lean`, `Strategic.lean` pure-strategy theorems, `game.py`, `models.js`):**
   * Within the narrow domain of *binary fixed-lot binding bids with strict failure losses (`D < O < U`) and certain residual backstops*, `Strategic.refusal`, `successful`, `failed`, `badExists`, `unique`, `cutoff`, `pivotal`, and `guarantee` are mathematically accurate and verified against 20,280 Python test cases and 2,048 JS fixtures.
   * `rollover-v1/audits/mathematical-audit.md` honestly derives the dispersion formula `K* = max(0, G - A/n)` and notes that refunds turn refusal into a weak equilibrium, even though those qualifications were not carried consistently into Lean or the interactive web UI.
4. **Eurostat monthly spreads and ECB SMP/LTRO stock figures (`rollover-v1/data/macro.csv`, `operations.csv`):**
   * The Eurostat 2008–2015 monthly yield/spread series (correctly preserving Greece's missing July 2015 observation without interpolation) and the ECB SMP nominal holdings (`€218B` total) and 3-year LTRO allotments (`€489.2B`, `€529.5B`) match official primary releases.
