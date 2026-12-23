---
slug_fr: /realisations/babasport
slug_en: /en/case-studies/babasport
title: Babasport · hébergement OVH et paiements Stripe
description: En 2025 nous avons réduit le coût d'hébergement de Babasport de 72 % et ses frais de paiement d'environ 10 %, avec deux migrations vers OVH et Stripe.
requete_principale: réduire le coût d'hébergement d'une application web
requetes_secondaires: [migration Heroku vers OVH, migration Mangopay vers Stripe, virements automatisés pour une marketplace]
h1: Le coût d'hébergement de Babasport réduit de 72 % et ses frais de paiement d'environ 10 %
schema: [Article]
secteur: marketplace de réservation d'activités sportives et de loisirs
periode: de 2020 à 2026
role: lead technique de l'application
---

# Le coût d'hébergement de Babasport réduit de 72 % et ses frais de paiement d'environ 10 %

En 2025 nous avons mené deux migrations pour Babasport : celle de son hébergement a réduit le coût d'hébergement de 72 %, soit près de 8 000 € par an, et celle de ses paiements a réduit les frais de paiement d'environ 10 %.

Khawa Technology est une société de développement web fondée en 2016 par François Koessler et Antoine Henry, basée à Souffelweyersheim près de Strasbourg et à La Rochelle. Nous avons assuré de 2020 à 2026 le lead technique de Babasport, marketplace parisienne de réservation d'activités sportives et de loisirs, qui encaissait pour le compte de ses prestataires et leur reversait leur part.

> Composant : `case-hero`.

## En chiffres

| Repère | Légende | Détail | Nature |
|---|---|---|---|
| - 72 % | Coût d'hébergement de Babasport | Après la migration de Heroku vers un serveur OVH, que nous avons menée en 2025, soit près de 8 000 € par an | notre travail |
| - 10 % | Frais de paiement de Babasport, environ | Après la migration de Mangopay vers Stripe, que nous avons menée en 2025 | notre travail |
| 14 000 | Virements automatisés vers les prestataires de Babasport | Plus de 14 000, de mai 2023 à la fin de la mission | volume |
| 45 000 | Commandes payées sur Babasport | Traitées par l'application pendant notre mission, de 2020 à 2026 | volume |

[Toutes nos réalisations et leurs résultats](/realisations)

> Composant : `stat-row`, quatre cases.

## Ce que nous avons fait

### Les paiements et les virements aux prestataires

En 2021 nous avons mis en place le 3D Secure 2 pour la directive DSP2. En 2023 nous avons automatisé les virements aux prestataires avec des garde-fous : un virement ne partait qu'après un délai de cinq jours, pour une commande entièrement payée, et jamais en double. Plus de 14 000 virements ont été faits de mai 2023 à la fin de la mission.

En 2025 nous avons migré les paiements de Mangopay vers Stripe, ce qui a réduit les frais de paiement d'environ 10 %. La migration a aussi couvert les cartes cadeaux et les remboursements, les virements aux prestataires étaient désormais préparés chaque nuit et nous avons ajouté une alerte sur le taux d'erreur de paiement.

### L'hébergement

En 2025 nous avons migré l'application de Heroku vers un serveur OVH, ce qui a réduit le coût d'hébergement de 72 %, soit près de 8 000 € par an. Nous avons mis en place la sauvegarde et la restauration de la base de données ainsi que la supervision de l'application.

[Maintenance et support](/maintenance-et-support)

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

## Ce que notre client en a dit

> Super travail de Khawa, très réactifs, arrangeants et toujours à la recherche de solutions pragmatiques.
> Au top, respect des délais, autonomie, responsabilité. Bref à recommander !

Antoine Petit, CEO de Babasport

> Composant : `testimonial`, variante single.

## Un premier appel gratuit

Si vous voulez revoir l'hébergement ou les paiements de votre application, nous serions très heureux d'en discuter avec vous lors d'un premier appel gratuit.

[Réserver un appel](/contact)

> Composant : `cta-banner`.
