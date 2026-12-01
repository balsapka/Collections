# Sonnet prompt: save the "talked to us" result-code classes

Paste everything below the line into the workplace UAT Sonnet.

---

## Goal

The RPC check (2026-11-27, `tmp_validation/uc1_rpc_check/`) marked every DCORE result name as
conversation / not a conversation / unclear. Our GRR UC1 deck's "talked to us" figure (46% cards / 51% loans,
March-August, 61-180) counts an account that has a conversation result or a transcript, with unclear results
kept. We need that class table as a standing reference. Copy it and the code behind it out; no new run.

## Deliverable

One file, `tmp_validation/uc1_rpc_check/talked_to_us_result_codes.md`, committed and pushed:

1. The "talked to us" definition used for the 46% / 51% (sources, window, unclear kept, transcript rule).
2. One row per result name, exactly as in the README / snippet: `result_name`, `class` (conversation / not a
   conversation / unclear), the one-line reason, and whether it is in `RIGHT_PARTY_CONTACT`
   (`crx_persona/_dcore_codes.py`). Sort by class, then name.
3. Any result names counted by the snippet that are not in `RIGHT_PARTY_CONTACT`, and any in
   `RIGHT_PARTY_CONTACT` the snippet never classed.
4. If the README and the snippet code disagree on a class, say so and give the class the code used.
5. **The full logic, verbatim**, in fenced `python` blocks, each headed with its file path: every function
   and config block in `tmp_validation/uc1_rpc_check/` that classes the result names and computes "talked to
   us" (conversation results, unclear kept, transcript match, window, 61-180 base), plus the helpers it imports
   from `tmp_validation/uc1_reach/` and `tmp_validation/uc1_refresh/` (reach frame, RPC loader, Genesys / PCA
   store to CIF). Leave out code that only builds other tables. End with the run command per model_id and the
   catalog entries it loads.

## Rules

- Take the classes from the snippet code and README as they ran; change nothing.
- Code verbatim, as committed in the workplace. Names and classes only: no counts tied to accounts, no account, CIF, agent or conversation ids.
