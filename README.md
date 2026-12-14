# Awesome Polymarket

A curated, structured map of Polymarket resources for builders, traders, and researchers.

This repository stores each resource exactly once as YAML, validates metadata against controlled taxonomy files, and generates human-readable indexes from the same source of truth.

## Featured Resources

- [Polymarket Documentation](https://docs.polymarket.com/): Official developer documentation covering APIs, trading concepts, and integration workflows. (official)
- [How Are Prediction Markets Resolved?](https://docs.polymarket.com/polymarket-learn/markets/how-are-markets-resolved): Official explainer for proposing and disputing market outcomes, including the practical resolution flow used on Polymarket. (official)
- [Polymarket_data Dataset](https://huggingface.co/datasets/SII-WANGZJ/Polymarket_data): Large hosted Polymarket dataset on Hugging Face with processed trade records and analysis-ready tables for empirical work. (third-party)
- [Polymarket Insights](https://flipsidecrypto.xyz/Ario/polymarket-insights-UZ3iq8): Flipside dashboard for tracking Polymarket trade flow, volume, and user activity from an onchain analytics perspective. (third-party)
- [The Anatomy of Polymarket](https://arxiv.org/abs/2603.03136): Academic paper analyzing Polymarket’s 2024 U.S. presidential market at transaction level with a careful volume decomposition. (third-party)
- [Building a Polymarket Copy Trading Bot](https://www.quicknode.com/guides/defi/polymarket-copy-trading-bot): QuickNode’s guide walks through a concrete Polymarket bot implementation for monitoring wallets and mirroring trades in real time. (third-party)

## Browse by Section

- [Official Resources](#official-resources) (10)
- [APIs & SDKs](#apis-sdks) (4)
- [Tutorials & Examples](#tutorials-examples) (4)
- [Market Data & Datasets](#market-data-datasets) (4)
- [Dashboards & Analytics](#dashboards-analytics) (9)
- [Research & Blogs](#research-blogs) (7)
- [Oracle, Resolution & Market Mechanism](#oracle-resolution-market-mechanism) (9)
- [Community & Media](#community-media) (5)
- [Related Prediction Markets](#related-prediction-markets) (3)

## Browse by Topic

- [API](docs/by-topic.md#api) (17)
- [CLOB](docs/by-topic.md#clob) (9)
- [Trading](docs/by-topic.md#trading) (32)
- [Data](docs/by-topic.md#data) (22)
- [Oracle](docs/by-topic.md#oracle) (7)
- [Resolution](docs/by-topic.md#resolution) (8)
- [Infrastructure](docs/by-topic.md#infra) (6)
- [Research](docs/by-topic.md#research) (15)
- [Automation](docs/by-topic.md#automation) (3)
- [Market Mechanism](docs/by-topic.md#market-mechanism) (10)
- [Sports](docs/by-topic.md#sports) (2)
- [Politics](docs/by-topic.md#politics) (6)
- [Macro](docs/by-topic.md#macro) (3)
- [Analytics](docs/by-topic.md#analytics) (22)

## Browse by Audience

- [Beginner](docs/by-audience.md#beginner) (13)
- [Developer](docs/by-audience.md#developer) (29)
- [Trader](docs/by-audience.md#trader) (28)
- [Researcher](docs/by-audience.md#researcher) (28)
- [Builder](docs/by-audience.md#builder) (37)

## Official Resources

- [Polymarket](https://polymarket.com/): The main Polymarket product site is the canonical entry point for browsing live markets and understanding the platform’s breadth. (official)
- [Polymarket API Introduction](https://docs.polymarket.com/api-reference/introduction): Official overview of Gamma, Data, CLOB, and Bridge APIs with the quickest map of how Polymarket’s interfaces fit together. (official)
- [Polymarket CLI](https://github.com/Polymarket/polymarket-cli): Official Rust CLI for browsing markets, managing positions, and placing orders from the terminal or scripts. (experimental, official)
- [Polymarket CLOB Client v2](https://github.com/Polymarket/clob-client-v2): Official TypeScript SDK for the modern CLOB API, covering market data, authentication, and order workflows. (official)
- [Polymarket Documentation](https://docs.polymarket.com/): Official developer documentation covering APIs, trading concepts, and integration workflows. (official)
- [Polymarket Examples](https://github.com/Polymarket/examples): Official example repository with working code for integrating market data and trading flows into real applications. (official)
- [Polymarket Python CLOB Client v2](https://github.com/Polymarket/py-clob-client-v2): Official Python SDK for the updated CLOB API with examples for market discovery, pricing, and authenticated trading. (official)
- [Polymarket Rust CLOB Client](https://github.com/Polymarket/rs-clob-client): Official Rust SDK for typed CLOB requests, WebSocket streaming, and authenticated trading integrations. (official)
- [Polymarket Subgraph Overview](https://docs.polymarket.com/developers/subgraph/overview): Official GraphQL entry point for indexed onchain positions, orders, activity, open interest, and PnL data. (official)
- [Polymarket WebSocket Overview](https://docs.polymarket.com/market-data/websocket/overview): Official reference for real-time market, user, sports, and live-data WebSocket feeds used by trading and monitoring tools. (official)

## APIs & SDKs

- [poly-websockets](https://github.com/nevuamarkets/poly-websockets): Plug-and-play WebSocket tooling for Polymarket price alerts that lowers the setup cost for live market monitoring. (third-party)
- [polymarket-gamma](https://github.com/0xJord4n/polymarket-gamma): Type-safe TypeScript client for the Gamma API that is useful for market discovery, events, tags, and read-only integrations. (third-party)
- [polymarket-go-gamma-client](https://github.com/ivanzzeth/polymarket-go-gamma-client): Go client for the Gamma REST API that is handy for backend services and data ingestion jobs written outside the JavaScript and Python ecosystems. (third-party)
- [polymarket-kit](https://github.com/HuakunShen/polymarket-kit): Fully typed SDK and proxy toolkit for Polymarket that helps builders work with the API through a cleaner TypeScript interface. (third-party)

## Tutorials & Examples

- [Building a Polymarket Copy Trading Bot](https://www.quicknode.com/guides/defi/polymarket-copy-trading-bot): QuickNode’s guide walks through a concrete Polymarket bot implementation for monitoring wallets and mirroring trades in real time. (third-party)
- [Getting to Know the Polymarket API](https://www.youtube.com/watch?v=9t2F7oQQkpA): A practical video walkthrough of the main Polymarket APIs that helps new builders orient themselves before writing code. (third-party)
- [Polymarket API for Developers](https://medium.com/chainstack/polymarket-api-for-developers-data-clob-and-polygon-rpc-b03e137d0500): Chainstack’s technical walkthrough is a compact overview of Polymarket’s data, CLOB, and Polygon infrastructure layers for developers. (third-party)
- [Polymarket Markets Data with Dune LiveFetch](https://dune.com/blog/polymarket-markets-data-a-success-story-for-livefetch-functions): Dune’s write-up shows how to combine Gamma API metadata with onchain data to build richer Polymarket analytics workflows. (third-party)

## Market Data & Datasets

- [poly_data](https://github.com/warproxxx/poly_data): End-to-end pipeline for collecting Polymarket markets, scraped fills, and processed trade data into analysis-ready outputs. (third-party)
- [Polymarket Trade Capture (5 Mar 2026)](https://huggingface.co/datasets/PolyData/polymarket_trade_capture_5Mar2026): Public trade-capture dataset for Polymarket fills that is useful for backtesting, microstructure analysis, and offline modeling. (third-party)
- [Polymarket_data Dataset](https://huggingface.co/datasets/SII-WANGZJ/Polymarket_data): Large hosted Polymarket dataset on Hugging Face with processed trade records and analysis-ready tables for empirical work. (third-party)
- [Polymarket_data Repository](https://github.com/SII-WANGZJ/Polymarket_data): Repository for a large-scale Polymarket data toolkit with collection scripts, processing code, and research-oriented transforms. (third-party)

## Dashboards & Analytics

- [PerpMeter Polymarket Meter](https://perpmeter.com/polymarket/): Dashboard that tracks how profitable Polymarket wallets are positioned on live Bitcoin markets and turns it into an up, down or neutral meter. (third-party)
- [Polymarket - Activity and Volume](https://dune.com/filarm/polymarket-activity): Dune dashboard focused on Polymarket trading activity and volume trends for a quick ecosystem-level pulse check. (third-party)
- [Polymarket Builders](https://dune.com/datadashboards/polymarket-builders): Dune dashboard for tracking the builder ecosystem around Polymarket, including app activity and builder-program context. (third-party)
- [Polymarket Insights](https://flipsidecrypto.xyz/Ario/polymarket-insights-UZ3iq8): Flipside dashboard for tracking Polymarket trade flow, volume, and user activity from an onchain analytics perspective. (third-party)
- [Polymarket Leaderboard](https://polymarket.com/leaderboard): Official leaderboard for exploring top traders by profit and volume across time windows and market categories. (official)
- [Polymarket Leaderboard](https://dune.com/genejp999/polymarket-leaderboard): Community Dune dashboard for ranking top Polymarket wallets and comparing trader performance at a glance. (third-party)
- [Polymarket Markets Data](https://dune.com/queries/3999457): Dune query for joining Gamma metadata and onchain trade data to study market-level Polymarket behavior in more detail. (third-party)
- [Polymarket Overview](https://dune.com/queries/6201245): Dune query that surfaces a compact Polymarket overview for ecosystem monitoring and quick exploratory analysis. (third-party)
- [Polymarket Trader PnL](https://dune.com/defioasis/polymarket-pnl): Dune dashboard that focuses on Polymarket trader profit and loss, making wallet-level performance analysis easier. (third-party)

## Research & Blogs

- [Exploring Decentralized Prediction Markets](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5910522): SSRN paper on Polymarket accuracy, trader skill, and bias using a very large trade-level dataset. (third-party)
- [Political Uncertainty and Credit Risk](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5163719): SSRN paper using Polymarket political contracts to model geopolitical uncertainty and sovereign credit risk. (third-party)
- [Prediction Markets and Beyond](https://blog.quicknode.com/prediction-markets-2025/): Third-party analysis of prediction-market infrastructure trends that uses Polymarket as a core ecosystem example. (third-party)
- [Price Discovery and Trading in Modern Prediction Markets](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5331995): SSRN study comparing Polymarket with other modern prediction venues and examining liquidity, arbitrage, and price discovery. (third-party)
- [The Anatomy of Polymarket](https://arxiv.org/abs/2603.03136): Academic paper analyzing Polymarket’s 2024 U.S. presidential market at transaction level with a careful volume decomposition. (third-party)
- [Under Pressure? Central Bank Independence Meets Blockchain Prediction Markets](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5366862): SSRN paper using Polymarket data to study rate expectations and beliefs around central bank independence. (third-party)
- [Unravelling the Probabilistic Forest](https://arxiv.org/abs/2508.03474): Research paper on arbitrage in Polymarket, including both market rebalancing and combinatorial arbitrage opportunities. (third-party)

## Oracle, Resolution & Market Mechanism

- [Conditional Token Framework](https://docs.polymarket.com/trading/ctf/overview): Official guide to the Conditional Token Framework that explains how Polymarket tokenizes Yes and No positions onchain. (official)
- [How Are Prediction Markets Resolved?](https://docs.polymarket.com/polymarket-learn/markets/how-are-markets-resolved): Official explainer for proposing and disputing market outcomes, including the practical resolution flow used on Polymarket. (official)
- [Polymarket Fees](https://polymarket.com/fees): Official fee schedule and fee-model reference for trading across Polymarket market categories. (official)
- [Polymarket Help Center](https://help.polymarket.com/): Official support hub for onboarding, market rules, fees, troubleshooting, and common operational questions. (official)
- [Polymarket Neg Risk CTF Adapter](https://github.com/Polymarket/neg-risk-ctf-adapter): Official contracts for multi-outcome negative-risk market structures, useful for understanding Polymarket’s election-style market design. (official)
- [Polymarket Resolution Concepts](https://docs.polymarket.com/concepts/resolution): Official guide to how markets resolve, how disputes work, and how winning positions are redeemed. (official)
- [Polymarket UMA CTF Adapter](https://github.com/Polymarket/uma-ctf-adapter): Official adapter contracts that connect Polymarket markets to UMA’s Optimistic Oracle for decentralized resolution. (official)
- [Positions & Tokens](https://docs.polymarket.com/concepts/positions-tokens): Official concept page on Polymarket outcome tokens, collateral backing, and how positions behave before and after resolution. (official)
- [Redeem Tokens](https://docs.polymarket.com/trading/ctf/redeem): Official redemption guide for exchanging winning CTF positions into USDC.e after a market has resolved. (official)

## Community & Media

- [PM Wiki](https://www.pm.wiki/): Community-maintained wiki and comparison hub for prediction-market platforms, terminology, and ecosystem references. (community)
- [Polymarket Builders Program](https://builders.polymarket.com/): Official builder hub for grants, leaderboard visibility, API access context, and ecosystem discovery around apps built on Polymarket. (official)
- [Polymarket Discord Support Guide](https://help.polymarket.com/en/articles/13364256-how-do-i-contact-support): Official support article that points users to Polymarket’s Discord support flow and safe ways to contact the team. (official)
- [polymarket.community](https://polymarket.community/): Community hub for prediction-market users focused on discovery, stats, and topic-based interaction around Polymarket. (experimental, community)
- [The Oracle by Polymarket](https://news.polymarket.com/p/welcome-to-the-oracle-by-polymarket): Official newsletter that turns notable market moves into readable analysis and is one of the best recurring media products in the ecosystem. (official)

## Related Prediction Markets

- [Augur](https://augur.net/): Long-running decentralized prediction-market protocol that remains an important reference point for Polymarket’s place in the ecosystem. (third-party)
- [Manifold](https://manifold.markets/): Play-money prediction market platform that provides a useful contrast to Polymarket’s real-money, onchain model. (third-party)
- [What is Kalshi?](https://help.kalshi.com/kalshi-101/what-is-kalshi): Official Kalshi overview page that helps readers compare Polymarket with the leading regulated U.S. event-contract exchange. (third-party)

## Contributing

See [docs/contribution-guide.md](docs/contribution-guide.md) for how to add resources, run validation, and regenerate derived files.

## License

Released under the [MIT License](LICENSE).
