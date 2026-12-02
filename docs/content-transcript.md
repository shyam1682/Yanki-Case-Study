# Re-imagining Yanki — Content Transcript

Verbatim source of truth for every piece of case-study copy on the webpage.

- **Source:** `Re-imagining Yanki.pdf` (single page, 1440 × 22,422 pt Figma export).
- **Method:** text layer extracted with PDFKit (`tools/extract-pdf-text.swift`). The only changes are removing kerning artifacts (spaces the extractor inserts inside words, e.g. "oppor tunity", "T h e  C h a l l e n g e"), each checked against page renders. Lines that wrapped in the PDF are joined with a single space. `python3 tools/verify-content.py --pdf-text <dump>` confirms every non-raster block occurs letter-for-letter in the PDF text layer.
- **Not changed:** spelling, punctuation (straight `'` apostrophes, curly “ ” on the three example prompts, ASCII ` - ` dashes, `...` as three periods), British/US variants, capitalization. Labels keep their text-layer case (e.g. "The Challenge", "before"); the page may uppercase them with CSS only.
- **Excluded:** text inside phone screenshots (UI strings such as "Shalom, Samuel!"). It ships with the original images.
- **Order:** web reading order, following the PDF top to bottom. Where a narrative and a pull quote sit side by side, the narrative comes first.

## Format

Each block is one line: `` - `ID` [type]{flags} text ``

| Type | Meaning |
|---|---|
| h1 – h4 | Headings (h2 = section label, h3 = section headline / sub-chapter / subsection, h4 = card, feature or annotation title) |
| p, quote, li, flow, chip, note, sticker | Paragraph, pull quote, list item, arrow sequence, chip, insight note, sticker |
| label | Small label or tag (e.g. "Purpose", "The challenge", "before") |
| dt / dd | Hero metadata label / value |
| num | Number badge (01, 02 ...) |
| th / tr | Table header row / table row; cells separated by ` | ` |

Flags: `{raster}` = transcribed from an image region of the PDF (no text layer), so excluded from the automatic PDF letter check. `num` blocks are also verified visually only, because the text layer stores badge digits out of order.

In `index.html`, each block is the element carrying `data-c="ID"`. Run `python3 tools/verify-content.py` to check the page against this file.

## HERO · Hero

- `HERO-001` [h1] Re-imagining Yanki
- `HERO-002` [h3] Turning a growing ecosystem into a simpler, more connected experience
- `HERO-003` [p] A mobile UX transformation focused on simplifying product complexity, strengthening information architecture, improving discoverability, and creating a scalable foundation for an evolving AI-powered ecosystem.
- `HERO-004` [dt] My Role
- `HERO-005` [dd] Product Designer
- `HERO-006` [dt] Focus
- `HERO-007` [dd] UX Strategy · Research & Insights · IA · Interaction Design · UI · AI Experience · Design Library
- `HERO-008` [sticker] I did it all!
- `HERO-009` [dt] Scope
- `HERO-010` [dd] Existing experience enhancement + new feature design
- `HERO-011` [dt] Platform
- `HERO-012` [dd] Mobile (iOS & Android)
- `HERO-013` [dt] Status
- `HERO-014` [dd] Designed & implemented

## CHAL · The Challenge

- `CHAL-001` [h2] The Challenge
- `CHAL-002` [h3] From a reactive assistant to a daily-life companion
- `CHAL-003` [p] YankiAi evolved from an AI assistant into a broader daily-life ecosystem spanning assistance, community, commerce, content, and Jewish tools.
- `CHAL-004` [p] As it grew, fragmented journeys, inconsistent patterns, and discoverability gaps created an opportunity for a more cohesive, proactive, and user-centered experience.
- `CHAL-005` [quote] I approached the project as a holistic UX transformation - balancing the existing product with new opportunities while establishing a more coherent foundation for future growth.
- `CHAL-006` [h4] so the clear steps were ...
- `CHAL-007` [flow] Existing product → Understand problems → Identify opportunities → Rethink experience → Introduce new capabilities → Establish scalable patterns → Implement.
- `CHAL-008` [h4] and the work involved...
- `CHAL-009` [chip] Understanding user needs
- `CHAL-010` [chip] Enhancing AI interactions
- `CHAL-011` [chip] Designing for personalization
- `CHAL-012` [chip] Re-thinking the product experience
- `CHAL-013` [chip] Creating a scalable information architecture
- `CHAL-014` [chip] Balancing innovation with constraints
- `CHAL-015` [chip] Modernizing interaction patterns
- `CHAL-016` [chip] Designing new experiences
- `CHAL-017` [chip] Building consistency
- `CHAL-018` [chip] Improving discoverability

## OPP · The Opportunity

- `OPP-001` [h2] The Opportunity
- `OPP-002` [h3] Evolving the product around how people actually use it
- `OPP-003` [p] The existing product had strong capabilities, but its growth created opportunities to make the experience more intuitive, consistent, and useful. The work therefore expanded beyond visual redesign into improving how users discover, understand, and interact with the ecosystem.
- `OPP-004` [th] Opportunities in the Existing Experience | How the UX Work Evolved
- `OPP-005` [tr] Growing number of features | Create a clearer product structure
- `OPP-006` [tr] Fragmented journeys | Establish consistent interaction patterns
- `OPP-007` [tr] Difficult-to-discover capabilities | Improve contextual discovery
- `OPP-008` [tr] Reactive AI interactions | Make AI more proactive and useful
- `OPP-009` [tr] Generic home experience | Introduce personalized discovery
- `OPP-010` [tr] Multiple service categories | Build a scalable information architecture
- `OPP-011` [tr] Inconsistent UI patterns | Modernize and establish reusable patterns
- `OPP-012` [tr] New capabilities being introduced | Design them as part of the ecosystem, not isolated features
- `OPP-013` [h4] The Shift...
- `OPP-014` [label] From
- `OPP-015` [p] A collection of powerful features users had to navigate.
- `OPP-016` [label] To
- `OPP-017` [p] A connected ecosystem that helps users discover, ask, act, and return with less effort.

## RES · Research - Insights to Direction

- `RES-001` [h2] RESEARCH - Insights to Direction
- `RES-002` [h3] Competitive & Ecosystem Analysis
- `RES-003` [p] Before restructuring the product, I analysed the existing experience to identify friction, discoverability gaps, feature relationships, and inconsistent patterns.
- `RES-004` [p] Rather than treating one product as a direct competitor, I studied specialized experiences across the ecosystem to understand user expectations, interaction patterns, content structures, and opportunities for improvement.
- `RES-005` [quote] The goal was to understand what to change, preserve, and evolve before redesigning.
- `RES-006` [note] Users needed clearer paths to value
- `RES-007` [note] The growing feature set needed stronger organization
- `RES-008` [note] AI needed to become more useful beyond a single chat
- `RES-009` [note] Frequently used tools needed to be easier to discover
- `RES-010` [note] Different experiences needed a more consistent interaction model
- `RES-011` [note] Personalization could turn Home into a more useful discovery surface
- `RES-012` [th]{raster} Feature | Sefaria | MyZmanim | GoDaven | KosherGPS | TorahAnytime | WhatsApp Groups / News Sites | YankiAI
- `RES-013` [tr]{raster} Centralized Platform | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓
- `RES-014` [tr]{raster} Prayer Times (Zmanim) | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ (Integrated)
- `RES-015` [tr]{raster} Minyan Finder | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | ✓ (Location-aware)
- `RES-016` [tr]{raster} Torah Study / AI Library | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ | ✓ (Sefaria + AI)
- `RES-017` [tr]{raster} Ask a Rabbi (Live/AI) | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ (Human + AI)
- `RES-018` [tr]{raster} Kosher Food Directory | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ✓ (+ YankiEats)
- `RES-019` [tr]{raster} Jewish Travel | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ (Travel Form)
- `RES-020` [tr]{raster} Streaming / Torah Videos | ✗ | ✗ | ✗ | ✗ | ✓ | ✗ | ✓ (TuTorah.tv)
- `RES-021` [tr]{raster} Marketplaze for Judaica | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ (Yanki Market)
- `RES-022` [tr]{raster} Custom AI Assistant | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ (Mitzvah AI)
- `RES-023` [tr]{raster} Multilingual Support | Limited | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ (4 Languages)
- `RES-024` [tr]{raster} Community Features | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ (but fragmented) | ✓ (Safe Platform)
- `RES-025` [tr]{raster} Mobile Availability | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ (Fully Responsive)

## IA · Reframing the Product: Information Architecture

- `IA-001` [h2] Reframing the Product: Information Architecture
- `IA-002` [h3] From a growing set of features to one understandable product system
- `IA-003` [label] The Strategic Shift
- `IA-004` [p] As YankiAi expanded, the challenge was no longer how to add more features, but how to make the growing ecosystem feel understandable and connected, clear and easy to navigate.
- `IA-005` [label] before
- `IA-006` [h4] Feature-led Discovery
- `IA-007` [p] Growing capabilities compete for space
- `IA-008` [chip] AI Chat
- `IA-009` [chip] YankiEats
- `IA-010` [chip] Marketplace
- `IA-011` [chip] Siddur
- `IA-012` [chip] Assistant
- `IA-013` [chip] Travel
- `IA-014` [chip] Music
- `IA-015` [chip] Community
- `IA-016` [label] AFTER
- `IA-017` [h4] Intent-led Destinations
- `IA-018` [p] A clear product model, creating confidence
- `IA-019` [chip] Home
- `IA-020` [chip] Ask AI
- `IA-021` [chip] Services
- `IA-022` [chip] Personal Assistant
- `IA-023` [chip] Account
- `IA-024` [p] Consistent entry points, with room to scale
- `IA-025` [h3] The New Product Model
- `IA-026` [p] The primary destinations make the whole product legible at a glance.
- `IA-027` [h4] Home
- `IA-028` [li] Discovery
- `IA-029` [li] Personalisation
- `IA-030` [li] Shortcuts
- `IA-031` [li] Notification
- `IA-032` [li] Location
- `IA-033` [h4] Ask Yanki
- `IA-034` [li] AI conversations
- `IA-035` [li] Prompts
- `IA-036` [li] Source selection
- `IA-037` [li] AI capabilities
- `IA-038` [h4] Personal Assistant
- `IA-039` [li] Human assistance
- `IA-040` [li] PA conversations
- `IA-041` [h4] Services
- `IA-042` [li] Commerce
- `IA-043` [li] Community
- `IA-044` [li] Lifestyle
- `IA-045` [li] Core Jewish experiences
- `IA-046` [h4] Account
- `IA-047` [li] Settings
- `IA-048` [li] Subscription
- `IA-049` [li] Memory
- `IA-050` [li] Preferences
- `IA-051` [h3] Services as a Scalable Hub
- `IA-052` [h4] Services
- `IA-053` [li] YankiShop
- `IA-054` [li] YankiEats
- `IA-055` [li] Groceries
- `IA-056` [li] Restaurants
- `IA-057` [li] Wines
- `IA-058` [li] Spirits
- `IA-059` [li] Community
- `IA-060` [li] YankiDrive
- `IA-061` [li] YankiTravel
- `IA-062` [li] Siddur
- `IA-063` [li] Music
- `IA-064` [quote] Instead of exposing every capability at the primary navigation level, Services became a scalable hub for experiences users intentionally choose to explore.
- `IA-065` [h3] Utilities vs. Services
- `IA-066` [h4] Home
- `IA-067` [li] Discovery
- `IA-068` [li] Personalisation
- `IA-069` [li] Shortcuts
- `IA-070` [li] Notification
- `IA-071` [li] Location
- `IA-072` [h4] Ask Yanki
- `IA-073` [li] AI conversations
- `IA-074` [li] Prompts
- `IA-075` [li] Source selection
- `IA-076` [li] AI capabilities
- `IA-077` [h4] Everyday Utilities
- `IA-078` [li] Mitzvah Time
- `IA-079` [li] Is It Kosher
- `IA-080` [li] Directory
- `IA-081` [li] Ask a Rabbi
- `IA-082` [li] MyZmanim
- `IA-083` [li] Mikvah
- `IA-084` [li] GoDevan
- `IA-085` [li] Global Hatzalah
- `IA-086` [li] Chaverim Assist
- `IA-087` [li] TorahAnytime
- `IA-088` [li] Video
- `IA-089` [quote] Utilities were treated as capabilities rather than destinations, available through Home shortcuts and relevant AI conversation sources without increasing navigation complexity.
- `IA-090` [h3] Contextual access
- `IA-091` [p] YankiAi contains a large ecosystem of AI capabilities, Jewish utilities, commerce, content, and assistance. Putting everything into navigation would create another layer of complexity.
- `IA-092` [flow] One capability → multiple relevant entry points → one consistent destination
- `IA-093` [quote] I designed multiple contextual entry points so the same capability could surface based on what the user is trying to accomplish.
- `IA-094` [label] Discover
- `IA-095` [h4] Home
- `IA-096` [p] Home acts as the personalized discovery layer.
- `IA-097` [li] Frequently used tools
- `IA-098` [li] Personalized recommendations
- `IA-099` [li] Suggested prompts
- `IA-100` [li] Next relevant actions
- `IA-101` [li] Quick access to everyday utilities
- `IA-102` [label] Purpose
- `IA-103` [p] Help users discover useful capabilities without needing to know where they live.
- `IA-104` [label] Access in context
- `IA-105` [h4] Ask Yanki
- `IA-106` [p] AI conversations became another way to reach capabilities. Relevant tools can be selected as conversation sources, allowing users to access capabilities while already expressing an intent.
- `IA-107` [p] For example:
- `IA-108` [li] “What's the next mitzvah time?”
- `IA-109` [li] “Find a kosher restaurant nearby.”
- `IA-110` [li] “Help me plan a trip.”
- `IA-111` [label] Purpose
- `IA-112` [p] Let users access functionality through natural intent instead of navigation.
- `IA-113` [label] Explore
- `IA-114` [h4] Services
- `IA-115` [p] For users who know what they want, Services provides a predictable destination for the broader ecosystem.
- `IA-116` [li] YankiEats
- `IA-117` [li] YankiShop
- `IA-118` [li] Community
- `IA-119` [li] YankiDrive
- `IA-120` [li] YankiTravel
- `IA-121` [li] Siddur
- `IA-122` [li] Music
- `IA-123` [p] YankiEats then branches into:
- `IA-124` [p] Groceries · Restaurants · Wines · Spirits
- `IA-125` [label] Purpose
- `IA-126` [p] Provide structured access without overwhelming the primary navigation.
- `IA-127` [label] Act
- `IA-128` [h4] Contextual utilities
- `IA-129` [p] Some capabilities don't need to become primary destinations.
- `IA-130` [p] Instead, they appear where they are most useful:
- `IA-131` [p] Mitzvah Time · Is It Kosher · Directory · Ask a Rabbi · MyZmanim · Mikvah · GoDevan · Global Hatzalah · Chaverim Assist · TorahAnytime · Video
- `IA-132` [p] These can surface through Home, AI conversations, or relevant flows.
- `IA-133` [label] Purpose
- `IA-134` [p] Keep powerful utilities available without turning navigation into a catalogue.

## CORE · Designing the Core Experience

- `CORE-001` [h2] Designing the Core Experience

## HOME · 01 - Home as a personalized starting point

- `HOME-001` [h3] 01 - Home as a personalized starting point
- `HOME-002` [num] 01
- `HOME-003` [h4] Context First
- `HOME-004` [p] Location and greeting establish the user's current context and create a sense of personal connection.
- `HOME-005` [num] 02
- `HOME-006` [h4] Time sensitive needs
- `HOME-007` [p] Next Mitzvah Time brings the most important, time-sensitive information to the top.
- `HOME-008` [num] 03
- `HOME-009` [h4] Immediate Access
- `HOME-010` [p] Tools & Services provide one-tap access to the most important capabilities, reducing friction for everyday actions.
- `HOME-011` [num] 04
- `HOME-012` [h4] Personalized Discovery
- `HOME-013` [p] Recommendations introduce relevant capabilities, content, and questions tailored to the user's interests and context.
- `HOME-014` [num] 05
- `HOME-015` [h4] Continuity
- `HOME-016` [p] Recent Chats and Frequently used tools help users pick up where they left off and return to what they use most.
- `HOME-017` [num] 06
- `HOME-018` [h4] Contextual Suggestions
- `HOME-019` [p] Helping users discover what to ask
- `HOME-020` [num] 07
- `HOME-021` [h4] Persistent AI Entry Point
- `HOME-022` [p] Keeping assistance one tap away

## AI · 02 - AI as an action layer

- `AI-001` [h3] 02 - AI as an action layer
- `AI-002` [num] 01
- `AI-003` [h4] AI Conversation Landing
- `AI-004` [p] A clean, focused entry point that invites users to ask anything in their everyday life.
- `AI-005` [num] 02
- `AI-006` [h4] Prompt Suggestions
- `AI-007` [p] Smart, contextual suggestions help users start quickly and explore possibilities. Prompts also gets changed based on the source selection.
- `AI-008` [num] 03
- `AI-009` [h4] Source Selection
- `AI-010` [p] Users choose where Al gets answers from to ensure accuracy, relevance and trusted context.
- `AI-011` [num] 04
- `AI-012` [h4] AI Conversationn
- `AI-013` [p] Clear, structured answers with sources, key points and easy follow-ups.
- `AI-014` [h4] How Ai Connects the Ecosystem
- `AI-015` [chip] AI Library
- `AI-016` [chip] Directory
- `AI-017` [chip] Ask a Rabbi
- `AI-018` [chip] Partners
- `AI-019` [chip] KosherNet
- `AI-020` [chip] Streaming
- `AI-021` [label] Yanki
- `AI-022` [li] Understands intent
- `AI-023` [li] Chooses the best source
- `AI-024` [li] Delivers clear answers
- `AI-025` [li] Takes action
- `AI-026` [chip] Answers
- `AI-027` [chip] Events
- `AI-028` [chip] Guidance
- `AI-029` [chip] Learning
- `AI-030` [chip] Services
- `AI-031` [chip] Tools

## SVC · 03 - Tools & Services

- `SVC-001` [h3] 03 - Tools & Services
- `SVC-002` [label] The challenge
- `SVC-003` [p] YankiAi brings together a wide range of experiences, from food and shopping to community, music, travel, transportation, and everyday Jewish tools, but they needed to feel like one connected ecosystem rather than a collection of separate destinations.
- `SVC-004` [label] Pain points:
- `SVC-005` [li] Fragmented service discovery
- `SVC-006` [li] Too many disconnected entry points
- `SVC-007` [li] Inconsistent experience patterns
- `SVC-008` [li] Limited continuity between services
- `SVC-009` [label] New service architecture
- `SVC-010` [flow] DISCOVER → ACCESS → USE → RETURN
- `SVC-011` [num] 01
- `SVC-012` [h4] Source Selection
- `SVC-013` [li] Single entry point
- `SVC-014` [li] Clear service categories
- `SVC-015` [li] Reduced navigation overhead
- `SVC-016` [li] Consistent visual language
- `SVC-017` [num] 02
- `SVC-018` [h4] Service Discovery
- `SVC-019` [li] Clear separation of food & drink
- `SVC-020` [li] Category-based browsing
- `SVC-021` [li] Faster path to ordering
- `SVC-022` [li] Consistent service experience
- `SVC-023` [num] 03
- `SVC-024` [h4] Commerce Discovery
- `SVC-025` [li] Search-led product discovery
- `SVC-026` [li] Clear category hierarchy
- `SVC-027` [li] Curated collections for exploration
- `SVC-028` [li] Simplified path to purchase
- `SVC-029` [num] 04
- `SVC-030` [h4] Community
- `SVC-031` [li] Unified feed for posts & events
- `SVC-032` [li] Quick content filtering
- `SVC-033` [li] Clear separation of user interests
- `SVC-034` [li] Easy participation through My Activity
- `SVC-035` [num] 05
- `SVC-036` [h4] Music
- `SVC-037` [li] Search-led music discovery
- `SVC-038` [li] Scannable song & artist listings
- `SVC-039` [li] Persistent playback controls
- `SVC-040` [li] Seamless browsing while listening
- `SVC-041` [num] 06
- `SVC-042` [h4] Siddur
- `SVC-043` [li] Clear prayer category selection
- `SVC-044` [li] Support for different prayer traditions
- `SVC-045` [li] Hebrew & transliterated labels
- `SVC-046` [li] Focused reading experience
- `SVC-047` [num] 07
- `SVC-048` [h4] YankiDrive
- `SVC-049` [li] One place for multiple ride options
- `SVC-050` [li] Clear separation of provider types
- `SVC-051` [li] Guided ride-request flow
- `SVC-052` [li] Flexible scheduling based on user needs
- `SVC-053` [num] 08
- `SVC-054` [h4] YankiTravel
- `SVC-055` [li] Personalized travel planning
- `SVC-056` [li] Step-by-step guided experience
- `SVC-057` [li] Preference-driven recommendations
- `SVC-058` [li] Kosher requirements integrated into planning

## LOC · 04 - Contextualizing the Experience

- `LOC-001` [h3] 04 - Contextualizing the Experience
- `LOC-002` [label] The challenge
- `LOC-003` [p] Yanki serves users across different locations, but many of its experiences depend on where the user is. Location therefore needed to become a reliable piece of context without becoming a constant source of friction.
- `LOC-004` [label] Pain points:
- `LOC-005` [li] Location is relevant across multiple experiences
- `LOC-006` [li] Different services may require different levels of location precision
- `LOC-007` [li] Users need control over the location Yanki uses
- `LOC-008` [li] Location selection needs to work whether the user searches, moves the map pin, or uses their current location
- `LOC-009` [li] The same location shouldn't need to be repeatedly configured across experiences
- `LOC-010` [label] New service architecture
- `LOC-011` [flow] SELECT → CONFIRM → SAVE → REUSE
- `LOC-012` [num] 01
- `LOC-013` [h4] Location as shared context
- `LOC-014` [li] Used for Al responses, services, and recommendations
- `LOC-015` [li] Powers local content and nearby experiences
- `LOC-016` [li] Saves time by eliminating repeated input
- `LOC-017` [num] 02
- `LOC-018` [h4] Search & Map
- `LOC-019` [li] Search by area or address
- `LOC-020` [li] Move the map pin
- `LOC-021` [li] Use current location
- `LOC-022` [num] 03
- `LOC-023` [h4] Using location across experiences

## PA · 05 - Personal Assistant as Human Support

- `PA-001` [h3] 05 - Personal Assistant as Human Support
- `PA-002` [label] The challenge
- `PA-003` [p] Yanki combines AI-driven assistance with access to human support. These two experiences needed to feel connected within the same product without creating confusion about what the user was interacting with.
- `PA-004` [label] The UX Question
- `PA-005` [p] When should Yanki answer, and when should a user be connected to a human?
- `PA-006` [label] New service architecture
- `PA-007` [label] AI Conversation
- `PA-008` [p] → Ask, explore, generate, discover, get answers
- `PA-009` [label] VS
- `PA-010` [label] Personal Assistant
- `PA-011` [p] → Request human help, coordinate tasks, get assistance
- `PA-012` [num] 01
- `PA-013` [h4] Managing ongoing and past requests
- `PA-014` [num] 02
- `PA-015` [h4] Keeping assistance conversational
- `PA-016` [th] Design decision | UX rationale
- `PA-017` [tr] Separate Human Assistant from AI Conversation | Sets clear expectations about who is responding
- `PA-018` [tr] Dedicated conversation history | Makes previous requests easier to revisit
- `PA-019` [tr] Active Conversation card | Gives priority to the request that needs attention
- `PA-020` [tr] Search conversations | Supports finding older requests
- `PA-021` [tr] Separate conversation threads | Keeps different requests and their context organized
- `PA-022` [tr] Explicit closed state | Distinguishes completed interactions from ongoing ones

## VAL · Validation & Learnings

- `VAL-001` [h2] Validation & Learnings
- `VAL-002` [h3] Design Evaluation
- `VAL-003` [p] Throughout the redesign, I reviewed the experience across its core journeys to ensure the new structure was clear, consistent and practical to use.
- `VAL-004` [h4] Navigation and feature discovery
- `VAL-005` [p] I reviewed how users could move between Home, AI Conversation, Tools & Services and Human Assistant. The focus was on making key experiences accessible without making the navigation feel overloaded.
- `VAL-006` [h4] AI and human assistance
- `VAL-007` [p] I evaluated the distinction between AI-powered responses and human-led support. AI Conversation was designed for asking questions, exploring information and accessing actionable responses, while Human Assistant was structured around ongoing requests and coordination.
- `VAL-008` [h4] Location as shared context
- `VAL-009` [p] I reviewed how location selection and confirmation could support relevant experiences across the app, rather than treating location as an isolated feature.
- `VAL-010` [h4] Consistency across features
- `VAL-011` [p] I reviewed the redesigned screens for consistent navigation, interaction patterns, spacing, hierarchy and component usage across the different features.
- `VAL-012` [h3] Key Learnings
- `VAL-013` [h4] A broad product needs a clear starting point
- `VAL-014` [p] Yanki brings together many tools and services. Presenting everything with equal emphasis would make the experience difficult to navigate. A personalized Home experience helps establish a clear starting point while keeping the wider ecosystem accessible.
- `VAL-015` [h4] AI should help users move forward, not just provide answers
- `VAL-016` [p] The value of AI extends beyond conversational responses. Actionable cards and relevant service entry points help connect information with the next step in the user's journey.
- `VAL-017` [h4] Different types of assistance need different interaction models
- `VAL-018` [p] AI Conversation and Human Assistant serve different purposes. Keeping them distinct helps set expectations about the type of assistance users can receive and how their requests will be handled.
- `VAL-019` [h4] Shared context can reduce repeated effort
- `VAL-020` [p] Location is relevant across multiple Yanki experiences. Treating it as shared context creates opportunities to make location-dependent interactions more connected and consistent.
- `VAL-021` [h4] Designing a complex ecosystem requires balancing consistency and flexibility
- `VAL-022` [p] A common design language helps users recognize familiar patterns, while individual features still need layouts and interactions suited to their specific purpose.
- `VAL-023` [h3] What I Would Validate Next
- `VAL-024` [p] As Yanki moves towards launch, I would validate the redesigned experience with users through usability testing, focusing on:
- `VAL-025` [li] How easily users discover and access key tools and services.
- `VAL-026` [li] Whether users understand the difference between AI Conversation and Human Assistant.
- `VAL-027` [li] Whether actionable AI responses help users complete their intended next step.
- `VAL-028` [li] Whether users can select, confirm and use their location across relevant experiences.
- `VAL-029` [li] Whether the navigation remains understandable as users move between different features.

## END · Closing

- `END-001` [h2] Thank you for reading!

---

## Appendix A · Source wording kept verbatim (flagged for the author)

These look like typos or inconsistencies in the source PDF. They are reproduced exactly; change them only on the author's instruction.

| Block(s) | Source text | Note |
|---|---|---|
| HERO-001 | Re-imagining Yanki | The PDF *renders* "Re-Imagining" (Figma title case) but the text is "Re-imagining". Using the text. |
| AI-010 | Users choose where Al gets answers ... | "Al" is A + lowercase L in the text layer (identical to "AI" in Inter). |
| LOC-014 | Used for Al responses, services, and recommendations | Same "Al" vs "AI". |
| AI-012 | AI Conversationn | Double "n". |
| AI-007 | Prompts also gets changed | Grammar. |
| AI-014 | How Ai Connects the Ecosystem | "Ai" casing. |
| RES-021 | Marketplaze for Judaica | Raster table; "Marketplaze". |
| IA-084, IA-131 vs RES-012 | GoDevan (utilities lists) vs GoDaven (competitor matrix) | Inconsistent spelling. |
| several | YankiAi / YankiAI / Yanki | Brand name variants. |
| IA-020 | Ask AI (After chips) vs "Ask Yanki" elsewhere | Naming variant. |
| IA-029, IA-068, RES-003 | Personalisation, analysed (British) vs personalized, organization (US) | Spelling variants. |
| SVC-012 | 01 Source Selection (Tools & Services hub) | Same title as the AI source picker (AI-009). |

## Appendix B · Allowed non-source text (page chrome)

Marked `data-chrome` in the HTML and ignored by the content check: skip link, header title and current-section label, "Contents", contents list entries, "Back to top", placeholder IDs and descriptions, image alt text, screen-reader-only text, carousel and scroll hints.
