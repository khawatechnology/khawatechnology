---
slug_fr: /realisations/babasport
slug_en: /en/case-studies/babasport
title: Babasport · OVH hosting and Stripe payments
description: In 2025 we cut Babasport's hosting cost by 72% and its payment fees by about 10%, with two migrations to OVH and Stripe.
requete_principale: reduce the hosting cost of a web application
requetes_secondaires: [Heroku to OVH migration, Mangopay to Stripe migration, automated payouts for a marketplace]
h1: Babasport's hosting cost cut by 72% and its payment fees by about 10%
schema: [Article]
secteur: marketplace for booking sports and leisure activities
periode: from 2020 to 2026
role: technical lead of the application
---

# Babasport's hosting cost cut by 72% and its payment fees by about 10%

In 2025 we carried out two migrations for Babasport: the migration of its hosting cut the hosting cost by 72%, about €8,000 a year, and the migration of its payments cut payment fees by about 10%.

Khawa Technology is a web development company founded in 2016 by François Koessler and Antoine Henry, based in Souffelweyersheim near Strasbourg and in La Rochelle, France. From 2020 to 2026 we were the technical leads of Babasport, a Paris marketplace for booking sports and leisure activities, which collected payments on behalf of its partners and paid them their share.

> Composant : `case-hero`.

## In figures

| Repère | Légende | Détail | Nature |
|---|---|---|---|
| - 72% | Babasport's hosting cost | After the migration from Heroku to an OVH server, which we carried out in 2025, about €8,000 a year | notre travail |
| - 10% | Babasport's payment fees, approximately | After the migration from Mangopay to Stripe, which we carried out in 2025 | notre travail |
| 14,000 | Automated payouts to Babasport's partners | More than 14,000, from May 2023 to the end of the engagement | volume |
| 45,000 | Paid orders on Babasport | Handled by the application during our engagement, from 2020 to 2026 | volume |

[All our case studies and their results](/en/case-studies)

> Composant : `stat-row`, quatre cases.

## What we did

### Payments and payouts to partners

In 2021 we set up 3D Secure 2 for the PSD2 directive. In 2023 we automated the payouts to partners with safeguards: a payout only went out after a five-day delay, for a fully paid order, and never twice. More than 14,000 payouts were made from May 2023 to the end of the engagement.

In 2025 we migrated the payments from Mangopay to Stripe, which cut payment fees by about 10%. The migration also covered gift cards and refunds. From then on the payouts to partners were prepared every night, and we added an alert on the payment error rate.

### Hosting

In 2025 we migrated the application from Heroku to an OVH server, which cut the hosting cost by 72%, about €8,000 a year. We set up the backup and restore of the database as well as the monitoring of the application.

[Maintenance and support](/en/maintenance-and-support)

> Composant : `prose-section`.

## Technologies

- Ruby on Rails
- Stripe
- Mangopay
- Sidekiq
- Docker
- Kamal
- Ansible
- OVH
- PostgreSQL
- Redis
- AppSignal

> Composant : `tag-list`.

## What our client said

> Very good work from Khawa, very reactive, arranging and always in search of pragmatic solutions.
> High quality service, keep their deadlines, autonomous, responsible. I recommend!

Antoine Petit, CEO of Babasport

> Composant : `testimonial`, variante single.

## A free first call

If you want to review the hosting or the payments of your application, we'd be very happy to talk about it on a free first call.

[Book a call](/en/contact)

> Composant : `cta-banner`.
