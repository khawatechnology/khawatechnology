---
slug_fr: /realisations/or-du-monde
slug_en: /en/case-studies/or-du-monde
title: OR DU MONDE · Rails, Spree and Next.js e-commerce since 2019
description: At OR DU MONDE add-to-cart errors went from 2% to zero, and this Paris jeweler's application, which dates from 2013, now runs on Rails 8.
requete_principale: custom e-commerce platform case study
requetes_secondaires: [Rails 3 to Rails 8 upgrade, Next.js storefront decoupled from Spree Commerce, Ruby on Rails e-commerce technical lead]
h1: OR DU MONDE's e-commerce platform, made more reliable and modernized since 2019
schema: [Article]
secteur: jewelry, online and in stores
periode: since 2019
role: technical leads of the e-commerce platform
---

# OR DU MONDE's e-commerce platform, made more reliable and modernized since 2019

At OR DU MONDE, the add-to-cart errors customers and sales staff ran into went from 2% to zero, and the application from 2013 that handles the online sales, production, stock and accounting of this Paris jeweler has moved up five major versions without a rewrite.

Khawa Technology is a web development company founded in 2016 by François Koessler and Antoine Henry, based in Souffelweyersheim near Strasbourg and in La Rochelle, France. We have been the technical leads of OR DU MONDE's e-commerce platform since 2019.

> Composant : `case-hero`.

## The results

| Repère | Légende | Détail | Nature |
|---|---|---|---|
| 2% to 0 | Add-to-cart errors at OR DU MONDE | The error rate customers and sales staff ran into, before and after our work on the cart | notre travail |
| 0.3 s | Add to cart at OR DU MONDE, instead of 3 s | Since the version upgrades of September 2026 | notre travail |
| < 300 ms | Average response time of OR DU MONDE's product API | Since 2025, instead of 2.7 s in March 2024. This API feeds every product page of the store and we worked on its cache and on precomputing the data | notre travail |
| 96 to 99 | Lighthouse scores on desktop for OR DU MONDE's store | Out of 100, instead of 68 to 96 depending on the page, between October and December 2026. We worked on page prerendering and on media loading | notre travail |
| 5 | Major version upgrades on OR DU MONDE's platform | From Rails 3.2 to Rails 8.1, without a rewrite, on an application from 2013 that we took over in 2019 | notre travail |
| 500,000 | Requests a day exceeded at peak | On OR DU MONDE's online store, which we designed and built and which has been in production since March 2023 | volume |
| + 46% | OR DU MONDE's online sales between 2019 and 2025 | Our client's growth, on the platform we are the technical leads of | croissance du client |

[All our case studies and their results](/en/case-studies)

> Composant : `stat-row`, sept cases.

## The context

OR DU MONDE is a Paris jeweler that sells online and in its physical stores, including franchised stores in Lyon and Bordeaux. Its application handles almost everything with very few third-party tools, from online sales to the production of the jewelry, stock and accounting.

When we took it over in 2019, this application, developed in-house since 2013, was stuck on Rails 3.2 and on an old version of Spree, the e-commerce software it is built on. So the first job was to bring it up to date, to be able to grow it afterwards.

Since then we have both been working on the platform. OR DU MONDE describes a need to us, we split it into small features that go to production one by one, and every change is reviewed by the other before it is integrated.

> Composant : `prose-section`.

## What we do for OR DU MONDE

### An application from 2013 brought up to date without a rewrite

In July and August 2019 we took the application from Rails 3.2 to Rails 5.2, and the modernized version has been in production since March 2020. We have kept going since, one version after another, and it now runs on Rails 8.1, five major versions later. Since the version upgrades of September 2026, add to cart takes 0.3 s instead of 3 s.

### An add to cart that no longer fails

Every add to cart triggered in cascade the stock update, the start of production and the sending of emails, and when this cascade took too long the customer or the salesperson saw an error. We first covered this code with automated tests, then we moved this logic out of the add to cart to run it in background jobs. The errors customers and sales staff ran into went from 2% to zero. We did this work on the cart in 2021.

### An online store separate from the back office

In 2022 OR DU MONDE wanted to rebuild its store to modernize it. We designed and built the new store in Next.js, decoupled from the Spree Commerce backend: it has been in production since March 2023 and it peaks above 500,000 requests a day.

We also work on its speed: the average response time of the product API, which feeds every product page, went from 2.7 s in March 2024 to under 300 ms since 2025, thanks to a cache and to precomputing the heaviest data. On desktop, the Lighthouse scores of the store's pages went between October and December 2026 from 68 to 96 depending on the page to a range of 96 to 99 out of 100, because we worked on page prerendering, on media loading and on the amount of JavaScript on first render.

### A price recomputed from metal rates

Customers design their piece of jewelry by choosing the metal, the stone, the engraving and the size, and the configurator recomputes the price from metal rates and the diamond price list. They can then pay by card, in installments or by bank transfer and pick up their order in store.

### The tools of the workshop and the stores

The same application serves OR DU MONDE's teams. The stores' sales staff enter their orders there, the workshop tracks the pieces and services ordered from suppliers there, from dispatch to inspection on receipt, and stock is kept there store by store, with the transfers between stores. On the accounting side, it produces the credit notes and the accounting exports and it checks VAT.

### A platform under our responsibility

The platform has been in production under our responsibility since 2019. We monitor it, we handle backups and restores and we installed it on a new server in 2024.

[Application takeover](/en/application-takeover) · [Maintenance and support](/en/maintenance-and-support) · [E-commerce development](/en/e-commerce)

> Composant : `prose-section`, avec un sous-titre par chantier.

## Technologies

- Ruby on Rails
- Spree Commerce
- MySQL
- Next.js
- React
- TypeScript
- Tailwind CSS
- Typesense
- Vercel
- Ansible
- Capistrano
- GitHub Actions
- RSpec
- Cypress

> Composant : `tag-list`.

## What our client says

> A great pleasure to work with François and Antoine, a sharp, efficient, and available team, delivering high quality and durable code.
> I highly recommend their services.

Sacha Pavan, CTO of OR DU MONDE

> Composant : `testimonial`, variante single.

## A free first call

If your online store runs on an application that needs to be taken over or grown over the long term, we'd be very happy to talk about it on a free first call.

[Book a call](/en/contact)

> Composant : `cta-banner`.
