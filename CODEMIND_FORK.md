# CodeMind is bolted onto this cognee fork

This is `topoteretes/cognee` forked to `divysinghvi/cognee` with CodeMind
(https://github.com/kajal-jotwani/Hangover) layered on top so CodeMind CI runs
on PRs to this fork. The cognee codebase is unchanged; CodeMind's python modules
+ GitHub Actions live alongside it.

A within-fork PR that reintroduces a hard-coded retry (instead of
`GenericAPIAdapter.MAX_RETRIES`) gets caught by CodeMind citing the retry-policy
decision remembered in the shared Cognee Cloud graph — a live, real-code catch.
