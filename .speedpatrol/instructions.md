# About the app

Tradewind Forever is a World of Warcraft: Forever addon in Lua 5.1. The game cannot run here. The
benchmarks run the offline spec harness the specs use, which stubs the client API and loads the files
`TradewindForever.toc` lists in order.

- Keep a change only when it speeds up a file the TOC loads or the gate itself. A change to a spec, a
  bench or other measuring code is not a speed-up.
- Every change must pass the full gate in `AGENTS.md` under "Commands", with the lua-language-server
  and StyLua versions `tools/toolchain.json` pins first on `PATH`.
- Generated data (`Data/Recipes.lua`, `Data/Credits.lua`, `tools/data/`), translations (`Locales/`), pinned contracts (`types/`) and the vendored
  `tools/forever_tools/` are never edited by hand.
- Commit only the files the change needs: no profiler output or scratch files.
- Use no network beyond the pinned fetches the gate and `prepare` make, and never start the game, Battle.net, Lutris or Wine.

## On pull requests

`.github/workflows/speedpatrol.yml` runs `speedpatrol compare` on every pull request: three A/B rounds
against the base branch, over `gate.specs` only, failing the job on a regression. Tradewind has no
bench script; `gate.typecheck` is for the local patrol.
