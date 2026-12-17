<p align="center"><img src="https://raw.githubusercontent.com/cjber/tradewind-forever/main/media/icon-400.png" width="96" alt=""></p>

<h1 align="center">Tradewind Forever</h1>

<p align="center">
See which recipes pay for each of your characters, from what they hold, in the Professions window.<br>
<a href="https://github.com/cjber/tradewind-forever/actions/workflows/ci.yml"><img src="https://github.com/cjber/tradewind-forever/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<a href="https://github.com/cjber/tradewind-forever/releases/latest"><img src="https://img.shields.io/github/v/release/cjber/tradewind-forever" alt="Latest release"></a>
<br><br><a href="https://github.com/sponsors/cjber"><img src="docs/github-sponsors-button.png" alt="Sponsor me on GitHub"></a> <a href="https://ko-fi.com/cjber"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support me on Ko-fi"></a>
</p>

Tradewind Forever adds a Tradewind tab to the Professions window. It ranks what each of your characters can craft right now from its own bags and bank, by profit per craft, and lists the reagents to buy to make the best ones again. It only lists and explains: it never crafts, buys or posts for you.

<p align="center"><img src="https://raw.githubusercontent.com/cjber/tradewind-forever/main/docs/screenshots/craft-now.png" width="640" alt="The Tradewind tab: crafts from every character and profession, with how many each can make, cost, profit and sales per day"></p>

Every craft your characters can make from what they hold, best profit first.

## Features

- **Craft now** ranks each character's recipes by profit per craft, counting only that character's own bags and bank. The footer adds up what crafting every profitable row would earn.
- **Recipe tooltips** list each reagent with how many you hold, what the reagents are worth, the sale price after the auction house cut and the profit.
- **Shopping** lists the reagents to buy to make the best rows again, each priced at the auction house or at a merchant you have visited.
- **Characters** shows each character's professions, how many recipes are recorded and when its bags and bank were last seen.
- **Search** narrows the open list as you type.
- **No guessed numbers.** A price or holding the addon does not know shows as `?` (sales per day as `-`) and is left out of every total, never counted as zero.

<p align="center"><img src="https://raw.githubusercontent.com/cjber/tradewind-forever/main/docs/screenshots/craft-now-tooltip.png" width="640" alt="A row's tooltip: each reagent and how many are held, their worth, the auction price after the cut, vendor price and profit"></p>

Hover a row to see where its cost and profit come from.

<p align="center"><img src="https://raw.githubusercontent.com/cjber/tradewind-forever/main/docs/screenshots/shopping.png" width="640" alt="The Shopping list: reagents to buy, how many, the price each and in total, and where to buy them, with ? where no price is known"></p>

What to buy to make the best rows again, and where to buy it.

<p align="center"><img src="https://raw.githubusercontent.com/cjber/tradewind-forever/main/docs/screenshots/characters.png" width="640" alt="The Characters list: each character's professions, recipe count and when its bags and bank were last seen"></p>

What is recorded for each character, and how fresh it is.

## Install

Take the zip from [Releases](https://github.com/cjber/tradewind-forever/releases) and extract it into the client's `Interface/AddOns/` folder (`_forever_` on the live client), so you end up with `AddOns/TradewindForever/TradewindForever.toc`.

## Usage

Open any profession and click the Tradewind tab on the right of the window.

| Command | What it does |
|---|---|
| `/tradewind`, `/tw` | Show the Tradewind tab (also from the addon compartment). Open a profession first: the game does not let an addon open the Professions window |
| `/tradewind report` | Show a report to copy into a bug report |

Open each character's professions once so its recipes are recorded, and its bank once so the bank is counted too.

## Prices

- **Auction prices** come from Auctionator or TradeSkillMaster when one is installed. Without either, auction prices show as `?`.
- **Merchant prices** are recorded from every merchant window you open, for items sold for gold. A reagent is priced at the merchant when that is cheaper than the auction house.
- **Sell prices** to a vendor come from the game's own item data.
- **Sales per day** come from TradeSkillMaster when installed.

## Known limitations

- A character shows as not scanned until you open its professions with the addon installed. Until you open its bank, it is counted from its bags only, and its craft counts carry a `+`.
- Without Syndicator, a character's bank is counted from the game's cached bank contents, and equipped items count as held.
- Recipes and vendor sell prices are bundled from the game's data; what the game shows in a window wins over them.

## Works alongside

Auctionator and TradeSkillMaster supply auction prices, and Syndicator what your other characters hold. All three are optional and read only through their public APIs. For skill-up chances and levelling routes in the same window, use [SkillUp Forever](https://www.curseforge.com/wow/addons/skillup-forever).

<!-- forever-family:start -->

## The Forever addons

Each one works on its own, and they work together when you install more than one.

| Addon | What it does | Issues |
|---|---|---|
| [Shortest Path Forever](https://www.curseforge.com/wow/addons/shortest-path-forever) | Plans journeys on foot, by air, by sea and through portals, with directions in the tracker. | [Issues](https://github.com/cjber/shortest-path-forever/issues) |
| [Adventure Guide Forever](https://www.curseforge.com/wow/addons/adventure-guide-forever) | Suggests quests for your level and routes you from one to the next. | [Issues](https://github.com/cjber/adventure-guide-forever/issues) |
| [SkillUp Forever](https://www.curseforge.com/wow/addons/skillup-forever) | Shows skill-up chances, recipe costs and levelling routes in the Professions window. | [Issues](https://github.com/cjber/skillup-forever/issues) |
| [Legacy Forever](https://www.curseforge.com/wow/addons/legacy-forever) | Shows your unfinished Legacy challenges on the world map and tracks the ones you choose. | [Issues](https://github.com/cjber/legacy-forever/issues) |
| [Tweaks Forever](https://www.curseforge.com/wow/addons/tweaks-forever) | Adds quest automation, rare alerts and merchant options to the game's settings. | [Issues](https://github.com/cjber/tweaks-forever/issues) |
| [Field Guide Forever](https://www.curseforge.com/wow/addons/field-guide-forever) | Keeps a cosmetic journal of the creatures you kill, zone by zone. | [Issues](https://github.com/cjber/field-guide-forever/issues) |
| [Commissions Forever](https://www.curseforge.com/wow/addons/commissions-forever) | Lists your commission turn-ins, the materials in your bags and the next NPC to visit. | [Issues](https://github.com/cjber/commissions-forever/issues) |
| [Macro Assist Forever](https://www.curseforge.com/wow/addons/macro-assist-forever) | Adds a macro window with every macro in one list, a mono editor with live checks, and history. | [Issues](https://github.com/cjber/macro-assist-forever/issues) |

Bug reports, feature requests and pull requests are welcome on each addon's GitHub. Everyone whose report or idea ships is thanked by name on the Thanks page in game, in the store page and in the changelog, unless they ask not to be.

For help, ideas and each day's release notes, join [cjber's Workshop on Discord](https://discord.gg/FpHugGxRJY).

<!-- forever-family:end -->

## Development

Run the gate in [Commands in AGENTS.md](AGENTS.md#commands); CI adds the simulator, the package build, actionlint, zizmor and gitleaks. [tools/README.md](tools/README.md) covers the `Data/` generators.

**Releasing:** follow the [release skill](.agents/skills/release/SKILL.md). The BigWigs packager publishes each changelog entry to GitHub.

**Translating:** German, French, Spanish, Brazilian Portuguese, Russian, Korean and Chinese, machine translated; corrections welcome through the [translation form](https://github.com/cjber/tradewind-forever/issues/new?template=translation.yml).

**Contributing:** read [CONTRIBUTING.md](https://github.com/cjber/.github/blob/main/CONTRIBUTING.md) and [AGENTS.md](AGENTS.md) first. Report security problems privately, as [SECURITY.md](https://github.com/cjber/.github/blob/main/SECURITY.md) describes.

## Support

The addon is free and stays GPL-3.0. If it saves you time, you can [sponsor me on GitHub](https://github.com/sponsors/cjber) or [buy me a coffee on Ko-fi](https://ko-fi.com/cjber).

## Credits

Recipes, reagents and vendor sell prices come from the game's own data via [wago.tools](https://wago.tools). Auction prices are read from [Auctionator](https://www.curseforge.com/wow/addons/auctionator) and [TradeSkillMaster](https://tradeskillmaster.com), and other characters' bags from [Syndicator](https://www.curseforge.com/wow/addons/syndicator); no code from any of them is copied.

<!-- forever-credits:start -->

Thanks to everyone who reports a bug or asks for a feature.

<!-- forever-credits:end -->

## Licence

GPL-3.0-or-later. Every input and its licence: [THIRD_PARTY.md](THIRD_PARTY.md).

Made by Cillian Berragan · [cillian.dev](https://cillian.dev) · [GitHub](https://github.com/cjber) · [Twitter](https://twitter.com/cjberragan)

Built with AI assistance.
