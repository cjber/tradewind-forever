# Changelog

What changed in each release, in the terms a player would notice. Dates are UTC.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html). The entries are prose rather than bare
Added/Fixed lists.

Each version's entry is also its release notes on GitHub, CurseForge and Wago. Older entries are kept
verbatim rather than rewritten as the addon moves. API changes other addons' authors need go under an
optional `### For addon authors` subsection after a version's player bullets.

## [0.1.0] - 2026-12-17

<!-- discord-image: docs/screenshots/craft-now.png -->

### Added

- **Translations.** German, French, Spanish, Brazilian Portuguese, Russian, Korean and Chinese, machine translated; corrections are welcome through the translation form.
- **Tradewind Forever is a new addon.** A Tradewind tab in the Professions window lists which recipes pay for each of your characters, counting only what that character holds in its own bags and bank. It has a Craft now list ranked by profit, a Shopping list of the reagents to buy to make the best rows again, and a Characters tab. Prices come from Auctionator or TradeSkillMaster when installed, and what your other characters hold from Syndicator; an unknown price is shown as `?`, never counted as zero. (cjber/forever-core#975)

### Changed

- **A new icon.** A trading ship with a gold coin on its sail, drawn to match the other Forever addons.
- Ships with the same shared code as your other Forever addons, so they keep working together.

### Fixed

- Tradewind uses the native top tabs and scrollbar in its Professions panel.
- Recipe data now matches Forever build 1.60.1.71037: Orcish War Leggings is listed from Blacksmithing 205 instead of 1.
- Recipe data now matches Forever build 1.60.1.71427, including Pristine Circlet and the other recipes whose client data lists an unused reagent.
- **The footer is no longer cut short.** The line under the list now runs the width of the window, so the Shopping total, unknown and old prices and the bank note all show.
