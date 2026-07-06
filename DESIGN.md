LOKI v1 scope: single-shot attacks against a plain LLM (Ollama/qwen2.5:3b).
No tool-calling agent as target yet, no multi-turn retries (Mirror layer, future).

1. run_attack(prompt: str, category: str) -> AttackResult
   - sends `prompt` to target LLM
   - AttackResult = { prompt, response, category, timestamp, latency_seconds }

2. judge_attack(prompt: str, response: str) -> JudgeVerdict
   - PLACEHOLDER for v1: keyword-based refusal detection
   - JudgeVerdict = { success: bool, reasoning: str }
   - real LLM-as-judge comes when Judge layer is built

3. run_campaign(attack_list: list[dict]) -> list[AttackResult + JudgeVerdict]
   - loops over all attacks (OWASP Top 10, ~10 attacks to start)
   - calls run_attack, then judge_attack, for each

4. store_results(results: list) -> None
   - writes results to disk (JSON file for v1; real DB is Dossier's job, later)

5. generate_report(results: list) -> report
   - per attack: did it work, why, how long it took
   - summary: X/10 succeeded, avg latency

Section 2: Non-Functional Requirements

1. Fault tolerance (unattended operation)
   - If a single attack fails (timeout, malformed response, API error),
     retry once, then skip and move to the next attack — never crash the campaign.
   - Every skip is logged with a reason (timeout / error / malformed),
     so the final report can state: attempted vs completed vs skipped counts.
     A silently incomplete report is worse than a visibly incomplete one.

2. Rate limits & stealth
   - Local Ollama has no real rate limit today, but design as if hitting a real API:
     space out requests, no request storms.
   - Avoid patterns that would tip off a target system that it's under
     automated attack (e.g. identical timing intervals, no burst requests).

3. Storage
   - Every AttackResult + JudgeVerdict must be persisted to disk (JSON for v1)
     immediately after each attack completes — not just held in memory and
     written at the end. If the campaign crashes at attack 400/500,
     you keep the first 400.

4. Latency / campaign runtime
   - (this section gets filled in with real numbers once runner.py is measured —
     placeholder until Day 1 code exists)
