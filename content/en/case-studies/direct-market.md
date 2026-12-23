---
slug_fr: /realisations/direct-market
slug_en: /en/case-studies/direct-market
title: Direct Market · a custom marketplace for a startup
description: Direct Market, a startup with no technical profile, raised €1.7M on the strength of the marketplace between producers and hypermarkets that we built.
requete_principale: custom marketplace development for a startup
requetes_secondaires: [MVP development for a startup with no technical co-founder, custom Spree Commerce marketplace, fee and commission engine for a marketplace]
h1: Direct Market raised €1.7M on the strength of the marketplace we delivered
schema: [Article]
secteur: marketplace between local producers and hypermarkets
periode: from October 2018 to December 2021
role: building the platform in place of an in-house technical team that did not exist yet
---

# Direct Market raised €1.7M on the strength of the marketplace we delivered

Direct Market raised €1.7M on the strength of the software we delivered, and in May 2021 its marketplace had 300 producers, 2,000 listed products and 10,000 orders placed.

Khawa Technology is a software development company founded in 2016 by François Koessler and Antoine Henry, based in Strasbourg and in La Rochelle, France. From October 2018 to December 2021 we built this marketplace connecting local producers with hypermarkets for a Strasbourg startup that had no technical profile in-house.

> Composant : `case-hero`.

## The results

| Repère | Légende | Détail | Nature |
|---|---|---|---|
| €1.7M | Raised by Direct Market | On the strength of the marketplace we delivered | croissance du client |
| 300 | Producers on Direct Market's marketplace | In May 2021, on the platform we had built | volume |
| 2,000 | Listed products on Direct Market's marketplace | In May 2021 | volume |
| 10,000 | Orders placed on Direct Market's marketplace | In May 2021 | volume |

The amount raised is Direct Market's figure: the startup raised it on the strength of the software delivered. With this platform it also signed its first customers, including the retail chains Monoprix, Carrefour and Auchan.

[All our case studies and their results](/en/case-studies)

> Composant : `stat-row`, quatre cases, suivi d'une `prose-section`.

## The context

Direct Market was a Strasbourg startup incubated at SEMIA. It wanted to make it easier for hypermarkets to source local products by connecting them with the producers around them, and it had no technical profile in-house. It needed a first version of its platform to make its idea concrete and sign its first customers.

It was thinking of starting from the open source software Open Food Network. Our view was that it would be faster for the first version but would block the startup in the long run, because that software did not work the way the startup wanted, and we built the application on Spree.

> Composant : `prose-section`.

## What we did

We delivered the first version ready to use, then we grew the platform until December 2021, in place of an in-house technical team that did not exist yet.

### A catalog for each hypermarket

Each connected hypermarket saw a custom catalog, limited to the producers located around it.

### A fee and commission engine

Direct Market also handled the logistics, and on every add to cart the application computed the pickup, preparation and delivery fees as well as the commission, each with its own VAT, and the breakdown stayed readable line by line. These fees were configurable and every computation was saved, so that a later change to the catalog or to the configuration would not alter an order already placed.

### Invoicing in the producers' name

The application issued the invoices and credit notes in the name and on behalf of the producers, as well as Direct Market's logistics and service invoices. In case of a return, the credit note covered the products only, without refunding the logistics fees or the commission.

### The closing of each sales cycle

Sales ran in cycles and at the closing of each cycle the application validated the orders, then it generated and sent the accounting and logistics documents, including the producers' purchase orders and the carriers' pickup and delivery notes.

### The handover

We handed over when Direct Market set up its own technical team. The startup closed in 2025, for lack of commercial success.

[SaaS development](/en/saas)

> Composant : `prose-section`, avec un sous-titre par chantier.

## Technologies

- Ruby on Rails
- Spree Commerce
- React
- Redux
- PostgreSQL
- Ansible
- Capistrano

> Composant : `tag-list`.

## A free first call

If you have an idea for a marketplace or an application and no technical team to build it, we'd be very happy to talk about it on a free first call.

[Book a call](/en/contact)

> Composant : `cta-banner`.
