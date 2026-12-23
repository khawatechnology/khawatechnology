---
slug_fr: /realisations/kelvin
slug_en: /en/case-studies/kelvin
title: Kelvin · WhatsApp bot, partner API and financing
description: Kelvin, a Station F startup, has called on us three times since 2024. The WhatsApp bot we built brought it new clients.
requete_principale: case study SaaS development within a team
requetes_secondaires: [Ruby on Rails developer for a SaaS startup, custom WhatsApp bot development, API for the partners of a SaaS]
h1: For Kelvin, a WhatsApp bot that brought it new clients, then two more engagements
schema: [Article]
secteur: energy renovation of buildings
periode: three engagements since 2024
role: development within the technical team
---

# For Kelvin, a WhatsApp bot that brought it new clients, then two more engagements

Kelvin signed new clients thanks to a new channel, the WhatsApp bot we built in 2024: it guided homeowners through photographing and filming their home and it had about fifty active chats a day at the end of the engagement.

Khawa Technology is a web development company founded in 2016 by François Koessler and Antoine Henry, based in Souffelweyersheim near Strasbourg and in La Rochelle, France. Kelvin, a Station F startup that generates energy renovation plans, has called on us three times since 2024.

> Composant : `case-hero`.

## The result

| Repère | Légende | Détail | Nature |
|---|---|---|---|
| 50 | Active chats a day, approximately, on Kelvin's WhatsApp bot | At the end of the engagement, in 2024. This new channel we built brought Kelvin new clients | notre travail |

Kelvin then entrusted us with two more engagements, from November 2024 to January 2025 and then from April to June 2026.

[All our case studies and their results](/en/case-studies)

> Composant : `stat-row`, une case, suivi d'une `prose-section`.

## The context

Kelvin is a Station F startup that works in the energy renovation of buildings. It generates renovation plans from the data it collects on each home, such as its energy performance certificate or satellite photos.

Its technical team called on us to release and test new features faster. We worked within this team, under its CTO, with its tools and its method, Shape Up: the product team wrote up the need, we split it into tasks that were tested and put into production one by one, and we proposed a simpler version when the need did not fit in the time planned.

> Composant : `prose-section`.

## What we did

### From February to July 2024, a WhatsApp bot to photograph homes

When a homeowner had run a simulation and wanted a more precise renovation plan, the bot opened a WhatsApp conversation with what Kelvin already knew about their home and it guided them through photographing and filming its walls and windows. The photos and videos then arrived in the back office to kick off the renovation project.

Kelvin had two requirements: to lose no message, even when there was a network problem, and to be able to change the bot's flow without breaking the conversations in progress. So every message received was saved before any processing and each step could be replayed on its own when an error occurred. We also added a manual mode, so that Kelvin's operations team could take over a conversation.

At the end of the engagement the bot had about fifty active chats a day, and this new channel brought Kelvin new clients. During this first engagement we also built the handling of several renovation scenarios for the same home.

### From November 2024 to January 2025, the platform opened to partners

Kelvin wanted its partners to be able to use its platform from their own tools. We added new endpoints to its API, with their documentation, so that a partner can search for an energy performance certificate, create a simulation, read and update the data of a home and retrieve its state before and after renovation. Since a simulation takes time, we designed asynchronous operations: the partner starts the computation, gets a response right away and comes back to read the result when it is ready.

We also built a map that can be embedded in partners' sites, and the sending of leads to a partner's API with a call log.

### From April to June 2026, the financing of renovation work

At Kelvin, each team configures the French renovation subsidies (Éco-PTZ, MaPrimeRénov' par geste, CEE) and its financing partners, and the simulator shows the monthly financing of each renovation scenario. For the CEE, the energy savings certificates, we built the configurable price grids, the share passed on to the customer and the file with its certificate as a PDF. A simulation can also be shared with another team, by invitation.

During this engagement we took part in writing the rules given to the team's AI agents, for generating migrations and for code review.

[SaaS development](/en/saas)

> Composant : `prose-section`, avec un sous-titre par mission.

## Technologies

- Ruby on Rails
- Hotwire
- Stimulus
- ViewComponent
- Avo
- PostgreSQL
- RSpec
- Capybara
- Swagger
- Pundit
- Mapbox

> Composant : `tag-list`.

## What our client says

> François and Antoine are exceptionally skilled Ruby on Rails developers who played a crucial role in delivering high-quality features to our clients.
> Over several months of close collaboration with our expert team, they integrated seamlessly.
> They demonstrated a remarkable ability to meet our team's rigorous quality standards while maintaining the speed required for delivery.
> They stand out for their expertise and their ability to propose tailored solutions that perfectly align with our needs.
> I wholeheartedly recommend them with the utmost confidence.

Guillaume Sempe, CTO of Kelvin

> Composant : `testimonial`, variante single.

## A free first call

If your team needs reinforcement to ship a feature or to open your SaaS application to your partners, we'd be very happy to talk about it on a free first call.

[Book a call](/en/contact)

> Composant : `cta-banner`.
