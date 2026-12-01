# Sonnet prompt: copy out the "talked to us" snippet

Paste everything below the line into the workplace UAT Sonnet.

---

The RPC check snippet (2026-11-27, `tmp_validation/uc1_rpc_check/`) classes every DCORE result name as
conversation / not a conversation / unclear and computes the "talked to us" figure of our GRR UC1 deck. We need
it as a standing reference. No new run.

Write `tmp_validation/uc1_rpc_check/talked_to_us_snippet.md`, commit and push: every file in
`tmp_validation/uc1_rpc_check/` verbatim (code in fenced `python` blocks, the README as is), each headed with its
path, plus the helpers it imports from `tmp_validation/uc1_reach/` and `tmp_validation/uc1_refresh/`, also
verbatim. Change nothing; no results files, no ids.
