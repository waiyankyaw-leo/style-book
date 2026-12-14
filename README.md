<img width="1500" alt="Style Book: real design systems, cut from live websites" src=".github/readme/banner.svg" />

<div align="center">

# Style Book

<strong>Real design systems as DESIGN.md files, measured from live websites.</strong>
<br /><br />

![DESIGN.md count](https://img.shields.io/badge/DESIGN.md%20count-148-c9a877?style=classic)
[![Last update](https://img.shields.io/github/last-commit/waiyankyaw-leo/style-book?label=Last%20update&style=classic)](https://github.com/waiyankyaw-leo/style-book/commits/main)
![Free](https://img.shields.io/badge/price-free-2f7d4f?style=classic)
[![License: MIT](https://img.shields.io/badge/license-MIT-2f5d8a?style=classic)](LICENSE)

[Browse all designs](https://style-book-stie.vercel.app/#patterns) · [Connect your AI tool](https://style-book-stie.vercel.app/#connect) · [Collection](#collection)

</div>

Use a brand’s colours, type, spacing and components in your project. Download one guide or connect your AI tool to search the whole library. Each guide explains where the measurements apply and what they leave out.

## What is DESIGN.md?

A plain-text design system that AI agents read to build consistent UI. It is just a markdown file in the [Google Stitch DESIGN.md format](https://stitch.withgoogle.com/docs/design-md/specification/): tokens at the top, plain-language rules below. No Figma export, no special tooling.

| File | Who reads it | What it defines |
|------|-------------|-----------------|
| `AGENTS.md` | Coding agents | How to build the project |
| `DESIGN.md` | Design agents | How the project should look and feel |

## How to use

1. Pick a style from the [collection](#collection).
2. Copy its `DESIGN.md` into your project root.
3. Ask your AI tool:

   > Build this using DESIGN.md. Use the tokens by name and follow the Do's and Don'ts.

## Connect with MCP

[Copy the setup prompt](https://style-book-stie.vercel.app/#connect) and paste it into your AI coding tool. You can also add **style-book** as a remote HTTP server. No API key is required.

```text
https://style-book-stie.vercel.app/api/mcp
```

> Find Nike in Style Book and show me its button styles.

The server can search the collection (`search_designs`), read a guide (`get_design`) or return its design tokens as JSON (`export_tokens`).

## Collection

### AI & Machine Learning

- [**Anthropic**](design-md/anthropic/DESIGN.md) · AI research lab. Warm surfaces, mixed serif and sans headings, editorial cards.
- [**ChatGPT Learn**](design-md/chatgpt/DESIGN.md) · AI learning hub. Search fields, suggestion chips, expandable examples.
- [**Claude**](design-md/claude/DESIGN.md) · AI assistant. Serif headlines, compact prompts, terracotta send buttons.
- [**Cohere**](design-md/cohere/DESIGN.md) · Enterprise AI. Centered headings and wide illustrations.
- [**Cursor**](design-md/cursor/DESIGN.md) · AI coding tool. Muted panels, pill buttons, orange links.
- [**Descript**](design-md/descript/DESIGN.md) · Audio and video editor. Cream serif type, wine panels and coral actions.
- [**ElevenLabs**](design-md/elevenlabs/DESIGN.md) · AI voice platform. Light typography, audio controls, voice selectors.
- [**Gemini**](design-md/gemini/DESIGN.md) · AI assistant. Rounded prompts and subscription comparisons.
- [**Google DeepMind**](design-md/deepmind/DESIGN.md) · AI research lab. Wide media and dense benchmark tables.
- [**Granola**](design-md/granola/DESIGN.md) · AI meeting notes. Paper textures, serif type and olive buttons.
- [**Grok**](design-md/grok/DESIGN.md) · AI assistant. Rounded prompts, quiet suggestions and blue plan highlights.
- [**HeyGen**](design-md/heygen/DESIGN.md) · AI video creation. Cyan actions, vertical video and translucent plans.
- [**Hugging Face**](design-md/huggingface/DESIGN.md) · Machine learning community. Dense model lists, monospace names, compact search.
- [**Lovable**](design-md/lovable/DESIGN.md) · AI app builder. Warm backgrounds, rounded prompts and plan cards.
- [**Luma**](design-md/luma/DESIGN.md) · Generative media. Moving imagery and video credit tables.
- [**Midjourney**](design-md/midjourney/DESIGN.md) · AI image creation. Narrow navigation, media filters and image grids.
- [**Mistral AI**](design-md/mistral/DESIGN.md) · AI model provider. Oversized headlines, square controls, product indexes.
- [**OpenAI Developers**](design-md/openai/DESIGN.md) · AI developer platform. Dark release banners, pill buttons, resource grids.
- [**Perplexity**](design-md/perplexity/DESIGN.md) · AI search. Rounded prompts and a persistent session list.
- [**Replicate**](design-md/replicate/DESIGN.md) · AI model hosting. Square frames, compact tabs and red links.
- [**Replit**](design-md/replit/DESIGN.md) · Cloud coding. Warm surfaces, quiet prompts and orange actions.
- [**Runway**](design-md/runway/DESIGN.md) · AI video tools. Cinematic frames and centered actions.
- [**Stability AI**](design-md/stability/DESIGN.md) · Generative AI. Full-width artwork, white type and violet buttons.
- [**v0**](design-md/v0/DESIGN.md) · AI app builder. Centered prompts, template galleries and pricing tables.

### Finance & Crypto

- [**Aave**](design-md/aave/DESIGN.md) · Savings app. Tight headlines and lavender actions.
- [**Binance**](design-md/binance/DESIGN.md) · Crypto exchange. Yellow actions, compact market tables, light and dark themes.
- [**Bybit**](design-md/bybit/DESIGN.md) · Crypto exchange. Orange actions and compact market boards.
- [**Coinbase**](design-md/coinbase/DESIGN.md) · Crypto exchange. Blue sign-up buttons and ranked asset rows.
- [**CoinGecko**](design-md/coingecko/DESIGN.md) · Market tracker. Summary tiles and dense coin rankings.
- [**CoinMarketCap**](design-md/coinmarketcap/DESIGN.md) · Market tracker. Raised summary cards and blue links.
- [**Crypto.com**](design-md/cryptocom/DESIGN.md) · Crypto exchange. Arabic UAE layout with blue actions on midnight.
- [**DefiLlama**](design-md/defillama/DESIGN.md) · DeFi analytics. Network filters, charts and monospaced totals.
- [**Dune**](design-md/dune/DESIGN.md) · Blockchain analytics. Serif headings and ruled dataset grids.
- [**Ethereum**](design-md/ethereum/DESIGN.md) · Blockchain network. Heavy headlines and violet actions.
- [**Etherscan**](design-md/etherscan/DESIGN.md) · Block explorer. Wide search, network stats and activity feeds.
- [**Kraken**](design-md/kraken/DESIGN.md) · Crypto exchange. Light display type and violet sign-up buttons.
- [**Ledger**](design-md/ledger/DESIGN.md) · Hardware wallets. Orange actions and square device cards.
- [**MetaMask**](design-md/metamask/DESIGN.md) · Crypto wallet. Condensed headlines on cool gray.
- [**OKX**](design-md/okx/DESIGN.md) · Crypto exchange. Black market screens and a high-contrast sign-up form.
- [**OpenSea**](design-md/opensea/DESIGN.md) · NFT marketplace. Dark collection grids and a blue sign-in pill.
- [**Phantom**](design-md/phantom/DESIGN.md) · Crypto wallet. Plum type and floating navigation on lavender.
- [**Polymarket Sports**](design-md/polymarket/DESIGN.md) · Prediction market. Sports event charts, outcome buttons and Combos panels.
- [**Rainbow**](design-md/rainbow/DESIGN.md) · Crypto wallet. Rounded white headings and a side index.
- [**Solana**](design-md/solana/DESIGN.md) · Blockchain network. Tight display type and white pill buttons.
- [**TradingView**](design-md/tradingview/DESIGN.md) · Charting platform. Crypto screener tabs, search and aligned market rows.
- [**Trust Wallet**](design-md/trustwallet/DESIGN.md) · Crypto wallet. Navy headlines and blue download buttons.
- [**Uniswap**](design-md/uniswap/DESIGN.md) · Token exchange. Paired amount fields and pink actions.

### Retail & E-commerce

- [**AliExpress**](design-md/aliexpress/DESIGN.md) · Retail marketplace. The Arabic storefront and product discovery.
- [**Etsy Community**](design-md/etsy/DESIGN.md) · Seller community. Plum panels, orange notices and compact discussions.
- [**IKEA**](design-md/ikea/DESIGN.md) · Furniture retail. Square photos, bold prices and round controls.
- [**Nike**](design-md/nike/DESIGN.md) · Sportswear brand. Oversized headlines, pill buttons, photo-led product grids.
- [**Shopify**](design-md/shopify/DESIGN.md) · Commerce platform. Campaign imagery and dark product demos.
- [**Walmart**](design-md/walmart/DESIGN.md) · Retail marketplace. Product search and department browsing.

### Media & Consumer Tech

- [**Apple**](design-md/apple/DESIGN.md) · Consumer technology. Centered product stories and paired blue actions.

### Gaming & Entertainment

- [**Nintendo**](design-md/nintendo/DESIGN.md) · Game and console maker. Red buttons, illustrated game cards, compact filters.
- [**PlayStation**](design-md/playstation/DESIGN.md) · Console storefront. Game launches and editorial features.
- [**Riot Games**](design-md/riotgames/DESIGN.md) · Game studio. News and game updates.
- [**Epic Games Store**](design-md/epicgames/DESIGN.md) · Game storefront. Portrait covers, white actions and blue discounts.
- [**Steam**](design-md/steam/DESIGN.md) · Game storefront. Store navigation and gift cards.
- [**The New York Times Games**](design-md/nytimes/DESIGN.md) · Daily puzzles. Blue feature bands and color-coded game tiles.
- [**Xbox**](design-md/xbox/DESIGN.md) · Console storefront. Featured titles and membership offers.

### Design & Creativity

- [**Adobe**](design-md/adobe/DESIGN.md) · Creative software. White campaign type, artwork and plan comparisons.
- [**Canva**](design-md/canva/DESIGN.md) · Design platform. White headlines on a violet-to-turquoise gradient.
- [**Figma**](design-md/figma/DESIGN.md) · Interface design. White title panels and colorful project grids.
- [**Framer**](design-md/framer/DESIGN.md) · Website builder. Wide video, short headlines and white buttons.
- [**Krea**](design-md/krea/DESIGN.md) · AI creative tools. Dark panels, small labels and image-led layouts.
- [**Recraft**](design-md/recraft/DESIGN.md) · AI design tools. Oversized type, yellow actions and violet plan details.
- [**Spline**](design-md/spline/DESIGN.md) · 3D design. Dark editor, pill buttons and colorful scenes.

### Education

- [**Codecademy**](design-md/codecademy/DESIGN.md) · Programming courses. Course discovery and registration.
- [**Coursera**](design-md/coursera/DESIGN.md) · Online courses. Promotional panels, rankings and course filters.
- [**Duolingo**](design-md/duolingo/DESIGN.md) · Language learning. Illustrated lessons and raised buttons.
- [**edX**](design-md/edx/DESIGN.md) · Online courses. Courses and qualifications.
- [**Wikipedia**](design-md/wikipedia/DESIGN.md) · Online encyclopedia. Language links around a central illustration.

### Productivity

- [**Asana**](design-md/asana/DESIGN.md) · Work management. Team onboarding and email entry.
- [**ClickUp**](design-md/clickup/DESIGN.md) · Team workspace. Workspace setup and plan discovery.
- [**Dropbox**](design-md/dropbox/DESIGN.md) · Cloud storage. Blue opening panels and warm white reading areas.
- [**Jira**](design-md/jira/DESIGN.md) · Project management. Split introductions and color-coded cards.
- [**Linear**](design-md/linear/DESIGN.md) · Issue tracking. Dark workspace panels and compact controls.
- [**Monday.com**](design-md/mondaycom/DESIGN.md) · Work management. Workspace introductions and department choices.
- [**Notion**](design-md/notion/DESIGN.md) · Productivity workspace. Centered copy and miniature document views.
- [**Slack**](design-md/slack/DESIGN.md) · Team communication. Violet actions and illustrated updates.
- [**Todoist**](design-md/todoist/DESIGN.md) · Task management. Task capture and app setup.
- [**Trello**](design-md/trello/DESIGN.md) · Project boards. Pale signup panels and bright blue feature bands.

### Developer Tools

- [**Cloudflare**](design-md/cloudflare/DESIGN.md) · Cloud network. Platform services and developer onboarding.
- [**Docker**](design-md/docker/DESIGN.md) · Container software. Developer tools and product information.
- [**GitHub**](design-md/github/DESIGN.md) · Code hosting. Centered headlines and a green signup action.
- [**GitLab**](design-md/gitlab/DESIGN.md) · Development platform. Project onboarding and trials.
- [**Postman**](design-md/postman/DESIGN.md) · API development. Terminal graphics and orange price highlights.
- [**Railway**](design-md/railway/DESIGN.md) · Cloud deployment. Service deployment and pricing.
- [**Raycast**](design-md/raycast/DESIGN.md) · Productivity launcher. Red lighting, dark surfaces and raised plans.
- [**Resend**](design-md/resend/DESIGN.md) · Email delivery. Serif headlines, fine outlines and mint checks.
- [**Sentry**](design-md/sentry/DESIGN.md) · Application monitoring. Illustrated headers and thick button borders.
- [**Supabase**](design-md/supabase/DESIGN.md) · Backend platform. Two-line headings and green highlights.
- [**Vercel**](design-md/vercel/DESIGN.md) · Cloud deployment. Monochrome surfaces and tightly spaced headings.
- [**Webflow**](design-md/webflow/DESIGN.md) · Website builder. Blue actions and finely divided plan comparisons.
- [**Windsurf**](design-md/windsurf/DESIGN.md) · AI coding. Desktop session boards and large plan prices.

### Automotive

- [**BMW**](design-md/bmw/DESIGN.md) · Regional automotive showroom. Model discovery in the Middle East.
- [**Mercedes-Benz**](design-md/mercedesbenz/DESIGN.md) · Automotive showroom. Vehicle features and regional links.
- [**Porsche**](design-md/porsche/DESIGN.md) · Sports cars. Model directory and region menu.

### Cloud Infrastructure

- [**AWS**](design-md/aws/DESIGN.md) · Cloud services. Service discovery and registration.
- [**DigitalOcean**](design-md/digitalocean/DESIGN.md) · Cloud infrastructure. Product discovery and setup.
- [**Google Cloud**](design-md/googlecloud/DESIGN.md) · Cloud services. Announcements and platform navigation.
- [**Render**](design-md/render/DESIGN.md) · Application hosting. Deploying services and exploring documentation.

### Cybersecurity

- [**1Password**](design-md/1password/DESIGN.md) · Password manager. Business security and account setup.
- [**Bitwarden**](design-md/bitwarden/DESIGN.md) · Password manager. Account setup and plan selection.
- [**Proton**](design-md/proton/DESIGN.md) · Privacy software. Account registration and private services.

### Design Inspiration

- [**Awwwards**](design-md/awwwards/DESIGN.md) · Website awards. Featured work and nominations.
- [**Mobbin**](design-md/mobbin/DESIGN.md) · Interface library. Design research and membership.

### Fashion & Retail

- [**Charles & Keith**](design-md/charleskeith/DESIGN.md) · Fashion accessories retailer. Tight product grids, fine borders, red sale prices.
- [**Zara at Inditex**](design-md/zara/DESIGN.md) · Fashion brand directory. Thin uppercase type and fine selection lines.

### Finance & Payments

- [**Stripe**](design-md/stripe/DESIGN.md) · Payment infrastructure. Light typography, violet actions and ruled grids.
- [**Wise**](design-md/wise/DESIGN.md) · International transfers. Account registration and conversion.

### Food & Delivery

- [**Deliveroo**](design-md/deliveroo/DESIGN.md) · Delivery service. Postcode search and local ordering.
- [**Starbucks**](design-md/starbucks/DESIGN.md) · Coffee shop. Seasonal menus and pickup orders.

### Healthcare & Fitness

- [**Fitbit**](design-md/fitbit/DESIGN.md) · Google Store wearables. Watches and fitness tracker comparisons.
- [**Headspace**](design-md/headspace/DESIGN.md) · Wellbeing app. Guided sessions and trial entry.
- [**Strava**](design-md/strava/DESIGN.md) · Fitness community. Activity tracking and registration.

### Luxury & Lifestyle

- [**Hermès**](design-md/hermes/DESIGN.md) · Luxury accessories. Collection features and shopping links.

### Marketing & CRM

- [**HubSpot**](design-md/hubspot/DESIGN.md) · Customer platform. Product demos and marketing services.
- [**Intercom**](design-md/intercom/DESIGN.md) · Customer support. Support products and trial entry.
- [**Mailchimp**](design-md/mailchimp/DESIGN.md) · Email marketing. Trial entry and campaign plans.

### Music & Audio

- [**Apple Music**](design-md/applemusic/DESIGN.md) · Web music player. Player navigation and sign-in.
- [**SoundCloud**](design-md/soundcloud/DESIGN.md) · Audio discovery. Search and listener onboarding.
- [**Spotify**](design-md/spotify/DESIGN.md) · Music streaming. Library navigation and horizontal music shelves.

### News & Publishing

- [**BBC**](design-md/bbc/DESIGN.md) · News publisher. Headline hierarchy and related reports.
- [**Substack**](design-md/substack/DESIGN.md) · Newsletter platform. Publishing and reader discovery.

### Photography

- [**500px**](design-md/500px/DESIGN.md) · Photography community. Interest selection and sign-in.

### Real Estate

- [**Property Finder**](design-md/propertyfinder/DESIGN.md) · Property marketplace. Location search and listing filters.

### Social Media

- [**Discord**](design-md/discord/DESIGN.md) · Community chat. Group conversations and app downloads.
- [**LinkedIn**](design-md/linkedin/DESIGN.md) · Professional network. Member registration and content discovery.
- [**Pinterest**](design-md/pinterest/DESIGN.md) · Visual discovery. Heavy headlines and overlapping images.
- [**Reddit Inc.**](design-md/reddit/DESIGN.md) · Community platform. Rounded headlines and large statistic cards.
- [**Threads**](design-md/threads/DESIGN.md) · Social feed. Signed-out feeds and account access.
- [**TikTok**](design-md/tiktok/DESIGN.md) · Short-form video platform. Video-first grids, quiet controls, pink-red actions.

### Sports

- [**ESPN**](design-md/espn/DESIGN.md) · Sports coverage. News and broadcast discovery.
- [**FIFA**](design-md/fifa/DESIGN.md) · Football tournaments. Match coverage and news.
- [**Formula 1**](design-md/formula1/DESIGN.md) · Motorsport news. Race reports and subscriptions.

### Travel & Transportation

- [**Agoda**](design-md/agoda/DESIGN.md) · Accommodation search. Destination search and travel categories.
- [**Airbnb**](design-md/airbnb/DESIGN.md) · Travel marketplace. Wide search, rounded photos and compact prices.
- [**Booking.com**](design-md/booking/DESIGN.md) · Travel booking. Navy navigation and an amber search frame.
- [**Skyscanner Backpack**](design-md/skyscanner/DESIGN.md) · Travel search design system. Navy headers and pale blue selections.
- [**Uber**](design-md/uber/DESIGN.md) · Ride booking. Light location fields on a black panel.

### Video & Streaming

- [**Disney+**](design-md/disneyplus/DESIGN.md) · Streaming subscriptions. Plan selection and viewing benefits.
- [**Netflix**](design-md/netflix/DESIGN.md) · Video streaming. Dark poster artwork and centered signup.
- [**Prime Video**](design-md/primevideo/DESIGN.md) · Video subscriptions. Film collections and featured series.
- [**Twitch**](design-md/twitch/DESIGN.md) · Live broadcasts. Channel navigation and discovery.
- [**Vimeo**](design-md/vimeo/DESIGN.md) · Video hosting. Hosting plans and featured films.
- [**YouTube**](design-md/youtube/DESIGN.md) · Video discovery. Compact navigation and a search prompt.

## What's inside each DESIGN.md

| # | Section | What it captures |
|---|---------|-----------------|
| 1 | Overview | Mood, density, what the design is for |
| 2 | Colors | Name, hex and where each colour is used |
| 3 | Typography | Font families and the full type scale |
| 4 | Layout | Spacing scale, grid, page widths |
| 5 | Elevation & Depth | Shadows and how surfaces stack |
| 6 | Shapes | Corner radius scale |
| 7 | Components | Buttons, inputs, cards, navigation, with hover and disabled states |
| 8 | Do's and Don'ts | Guardrails that keep the look right |
| 9 | Responsive Behavior | Breakpoints and what changes at each |
| 10 | Iteration Guide | How to extend it without drifting |
| 11 | Known Gaps | What could not be measured, said plainly |

Each brand folder contains its DESIGN.md.

## Contributing

- **Fix a value:** open an issue with the page URL, the element and the value you measured.
- **Ask for a brand:** open an issue with the site you want.
- **Add a brand:** see [CONTRIBUTING.md](CONTRIBUTING.md).

The full guide is in [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE).
