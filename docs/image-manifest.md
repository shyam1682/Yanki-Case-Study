# Re-imagining Yanki — Image Manifest

Every image location from the source PDF, its placeholder on the webpage, and its replacement status.

- **PDF location:** the source is one 1440 × 22,422 pt page, so locations are given as `p.1, y = top–bottom` in points from the top of the page.
- **Phone ratio:** standard screens are about 293 × 645 pt in the PDF, a ratio of **0.454** (≈ 390 × 858). If your exports differ (e.g. 390 × 844), only the `--ar` value on the placeholder changes.
- **Status values:** `Placeholder` → `Ready for replacement` (file received) → `Replaced` (live on the page).

## Inventory

| # | Image ID | PDF location | Section | Image description | Layout type | Aspect ratio | Placeholder location | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | `hero-device-mockup` | p.1, y 60–580 | Hero | Two tilted iPhones (dark UI): AI conversation landing and Home screen | Single, hero | ≈ 1 : 1 | Hero, right column; below the intro on mobile | Placeholder |
| 2 | `home-screen-annotated` | p.1, y 7800–9610 | 01 - Home | Full-length Home screen: location, greeting, Next Mitzvah Time, Tools & Services, Recommended for you, Recent Chats, Your Frequent tools, Quick Questions, Ask Yanki bar | Annotated tall screen | ≈ 390 : 1818 (0.215) | Centre of the Home walkthrough, annotations 01–07 around it | Placeholder |
| 3 | `ai-conversation-landing` | p.1, y 9810–10455 | 02 - AI | "What Mitzvah can AI help you with?" landing with prompt carousel and input bar | Annotated screen (AI flow 1/3) | phone 0.454 | AI walkthrough centre, annotations 01–02 | Placeholder |
| 4 | `ai-source-selection` | p.1, y 10700–11345 | 02 - AI | "Select source" bottom sheet (AI Library, Directory, Ask a Rabbi, Partners, KosherNet, Streaming) | Flow (AI flow 2/3) | phone 0.454 | Under feature 03 Source Selection | Placeholder |
| 5 | `ai-conversation-response` | p.1, y 10700–11345 | 02 - AI | Structured AI answer to "Write a speech about siyum maseches" | Flow (AI flow 3/3) | phone 0.454 | Under feature 04 AI Conversationn | Placeholder |
| 6 | `brand-yanki-mark` | p.1, y 11545–11605 | 02 - AI | Yanki logo mark (blue rosette) | Diagram icon | 1 : 1 | Centre node of "How Ai Connects the Ecosystem" | Placeholder |
| 7 | `services-tools-hub` | p.1, y 12740–13385 | 03 - Tools & Services | Tools & Services hub: YankiEats, YankiShop, Community, Music, Siddur, YankiDrive, YankiTravel | Gallery (services row 1) | phone 0.454 | Feature 01 Source Selection | Placeholder |
| 8 | `services-yankieats` | p.1, y 12740–13385 | 03 - Tools & Services | YankiEats: Order Food (Groceries, Restaurants), Order Drinks (Wines, Spirits) | Gallery (services row 1) | phone 0.454 | Feature 02 Service Discovery | Placeholder |
| 9 | `services-yankishop` | p.1, y 12740–13385 | 03 - Tools & Services | YankiShop: search, Popular Categories, promo banner, Featured Collections | Gallery (services row 1) | phone 0.454 | Feature 03 Commerce Discovery | Placeholder |
| 10 | `services-community-feed` | p.1, y 13705–14350 | 03 - Tools & Services | Community feed (All / Posts / Events) with event cards | Gallery (services row 2) | phone 0.454 | Feature 04 Community | Placeholder |
| 11 | `services-music` | p.1, y 13705–14350 | 03 - Tools & Services | Music: search, song list, mini player | Gallery (services row 2) | phone 0.454 | Feature 05 Music | Placeholder |
| 12 | `services-siddur` | p.1, y 13705–14350 | 03 - Tools & Services | Siddur: Prayer Categories (Ashkenaz, Sefard, Sefardic/Edot Mizrach, Ari) | Gallery (services row 2) | phone 0.454 | Feature 06 Siddur | Placeholder |
| 13 | `services-yankidrive-overview` | p.1, y 14635–15280 | 03 - Tools & Services | YankiDrive intro: ride-share, local taxi, community drivers, "Schedule a Ride" | Pair (YankiDrive 1/2) | phone 0.454 | Feature 07 YankiDrive, left | Placeholder |
| 14 | `services-yankidrive-schedule` | p.1, y 14635–15280 | 03 - Tools & Services | "Schedule a Ride" form | Pair (YankiDrive 2/2) | phone 0.454 | Feature 07 YankiDrive, right | Placeholder |
| 15 | `services-yankitravel-overview` | p.1, y 15565–16210 | 03 - Tools & Services | YankiTravel intro: Personalized Itinerary, Kosher Friendly, Expert Support, "Plan My Trip" | Pair (YankiTravel 1/2) | phone 0.454 | Feature 08 YankiTravel, left | Placeholder |
| 16 | `services-yankitravel-kosher-step` | p.1, y 15565–16210 | 03 - Tools & Services | Step 2 of 8: Kosher Dietary Requirements form | Pair (YankiTravel 2/2) | phone 0.454 | Feature 08 YankiTravel, right | Placeholder |
| 17 | `location-saved-addresses` | p.1, y 17205–17850 | 04 - Contextualizing | "Select Your Location": search, Use Current Location, Add New Address, saved addresses | Flow (location 1/2) | phone 0.454 | Feature 01 Location as shared context | Placeholder |
| 18 | `location-map-confirm` | p.1, y 17205–17850 | 04 - Contextualizing | Map with pin, "Using this location", "Confirm & Proceed" | Flow (location 2/2) | phone 0.454 | Feature 02 Search & Map | Placeholder |
| 19 | `location-ai-hatzalah` | p.1, y 18010–18655 | 04 - Contextualizing | AI conversation "Call Hatzalah" with location card and tutorials | Gallery (reuse 1/3) | phone 0.454 | Feature 03, first | Placeholder |
| 20 | `location-ai-route` | p.1, y 18010–18655 | 04 - Contextualizing | AI conversation "provide route to Ahmedabad" with map | Gallery (reuse 2/3) | phone 0.454 | Feature 03, second | Placeholder |
| 21 | `location-restaurants-nearby` | p.1, y 18010–18655 | 04 - Contextualizing | Restaurants near you (New York) | Gallery (reuse 3/3) | phone 0.454 | Feature 03, third | Placeholder |
| 22 | `pa-conversation-list` | p.1, y 19385–20030 | 05 - Personal Assistant | Personal Assistant list: Active Conversation card, Closed Conversations | Pair (PA 1/2) | phone 0.454 | Feature 01 Managing ongoing and past requests | Placeholder |
| 23 | `pa-conversation-thread` | p.1, y 19385–20030 | 05 - Personal Assistant | Personal Assistant chat thread (Mexico trip request) | Pair (PA 2/2) | phone 0.454 | Feature 02 Keeping assistance conversational | Placeholder |

### Groups (kept together on the page)

| Group | Images | Behaviour on mobile |
|---|---|---|
| AI flow | 3 → 4 → 5 | Landing first (annotated), then 4 and 5 as a two-screen carousel |
| Services row 1 | 7, 8, 9 | Each stays under its own feature title |
| Services row 2 | 10, 11, 12 | Each stays under its own feature title |
| YankiDrive | 13, 14 | Two-screen carousel |
| YankiTravel | 15, 16 | Two-screen carousel |
| Location flow | 17, 18 | Each under its own feature (01, 02) |
| Location reuse | 19, 20, 21 | Three-screen carousel |
| Personal Assistant | 22, 23 | Each under its own feature (01, 02) |

## Not images (rebuilt as HTML)

These regions of the PDF are built as real text so they stay readable, searchable, responsive and verifiable: the competitor comparison matrix (p.1, y 3533–4092; a raster image in the PDF), both two-column tables, the step and architecture flows, all chips, the Before/After and From/To comparisons, The New Product Model, Services as a Scalable Hub, Utilities vs. Services, the Contextual access cards, AI Conversation vs Personal Assistant, and the "How Ai Connects the Ecosystem" diagram (its 12 icons are inline SVG; only the centre logo is an image).

## How to supply and replace images

1. **Export:** use the Image ID as the file name, e.g. `services-music.png`. Phone screens at 2× (≈ 780 px wide), the tall Home screen at 2× full length, the hero mockup at least 1600 px wide, the logo as SVG if available.
2. **Drop files in** `assets/images/`. I'll convert them to WebP (keeping originals out of the published folder if you prefer), set exact `width`/`height`, and swap each placeholder:

   ```html
   <!-- before -->
   <figure class="ph" data-image-id="services-music" style="--ar: 390/858"> … </figure>
   <!-- after -->
   <figure class="shot" data-image-id="services-music">
     <img src="assets/images/services-music.webp" width="780" height="1716"
          alt="Music screen with song search, track list and mini player" loading="lazy" decoding="async">
   </figure>
   ```
3. **Update** the Status column above to `Replaced`.

Note for the exports: a few UI strings inside the screens look like typos ("Assistnat", "SIddur", "Chocking", "Tack Bell", "Cheses Call"). They're part of the images, so fix them in Figma if you want them changed.
