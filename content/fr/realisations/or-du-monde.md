---
slug_fr: /realisations/or-du-monde
slug_en: /en/case-studies/or-du-monde
title: OR DU MONDE · e-commerce Rails, Spree et Next.js depuis 2019
description: Chez OR DU MONDE les erreurs à l'ajout au panier sont passées de 2 % à zéro, et l'application de 2013 de cette joaillerie tourne aujourd'hui sous Rails 8.
requete_principale: étude de cas plateforme e-commerce sur mesure
requetes_secondaires: [montée de version de Rails 3 à Rails 8, boutique Next.js découplée de Spree Commerce, responsable technique e-commerce Ruby on Rails]
h1: La plateforme e-commerce d'OR DU MONDE, fiabilisée et modernisée depuis 2019
schema: [Article]
secteur: joaillerie en ligne et en boutiques
periode: depuis 2019
role: responsables techniques de la plateforme e-commerce
---

# La plateforme e-commerce d'OR DU MONDE, fiabilisée et modernisée depuis 2019

Chez OR DU MONDE, les erreurs que rencontraient les clients et les vendeurs à l'ajout au panier sont passées de 2 % à zéro, et l'application de 2013 qui gère la vente en ligne, la production, les stocks et la comptabilité de cette joaillerie parisienne a franchi cinq versions majeures sans réécriture.

Khawa Technology est une société de développement web fondée en 2016 par François Koessler et Antoine Henry, basée à Souffelweyersheim près de Strasbourg et à La Rochelle. Nous sommes responsables techniques de la plateforme e-commerce d'OR DU MONDE depuis 2019.

> Composant : `case-hero`.

## Les résultats

| Repère | Légende | Détail | Nature |
|---|---|---|---|
| 2 % à 0 | Erreurs à l'ajout au panier chez OR DU MONDE | Le taux d'erreurs que rencontraient les clients et les vendeurs, avant et après notre travail sur le panier | notre travail |
| 0,3 s | Ajout au panier chez OR DU MONDE, au lieu de 3 s | Depuis les montées de version de septembre 2026 | notre travail |
| < 300 ms | Temps de réponse moyen de l'API produit d'OR DU MONDE | Depuis 2025, au lieu de 2,7 s en mars 2024. Cette API alimente chaque page produit de la boutique et nous avons travaillé sur son cache et sur le précalcul des données | notre travail |
| 96 à 99 | Scores Lighthouse sur ordinateur de la boutique d'OR DU MONDE | Sur 100, au lieu de 68 à 96 selon la page, entre octobre et décembre 2026. Nous avons travaillé sur le prérendu des pages et sur le chargement des médias | notre travail |
| 5 | Versions majeures franchies par la plateforme d'OR DU MONDE | De Rails 3.2 à Rails 8.1, sans réécriture, sur une application de 2013 que nous avons reprise en 2019 | notre travail |
| 500 000 | Requêtes par jour dépassées en pointe | Sur la boutique en ligne d'OR DU MONDE, que nous avons conçue et développée et qui est en production depuis mars 2023 | volume |
| + 46 % | Ventes en ligne d'OR DU MONDE entre 2019 et 2025 | La croissance de notre client, sur la plateforme dont nous sommes responsables techniques | croissance du client |

[Toutes nos réalisations et leurs résultats](/realisations)

> Composant : `stat-row`, sept cases.

## Le contexte

OR DU MONDE est une joaillerie parisienne qui vend en ligne et dans ses boutiques physiques, dont des boutiques franchisées à Lyon et Bordeaux. Son application gère presque tout avec très peu d'outils tiers, de la vente en ligne à la production des bijoux, aux stocks et à la comptabilité.

Quand nous l'avons reprise en 2019, cette application développée en interne depuis 2013 était bloquée sur Rails 3.2 et sur une ancienne version de Spree, le logiciel e-commerce sur lequel elle est construite. Le premier chantier a donc été de la remettre à jour, pour pouvoir ensuite la faire évoluer.

Depuis nous travaillons tous les deux sur la plateforme. OR DU MONDE nous expose un besoin, nous le découpons en petites fonctionnalités qui se mettent en production une par une, et chaque modification est relue par l'autre avant d'être intégrée.

> Composant : `prose-section`.

## Ce que nous faisons pour OR DU MONDE

### Une application de 2013 remise à jour sans réécriture

En juillet et août 2019 nous avons porté l'application de Rails 3.2 à Rails 5.2, et la version modernisée est en production depuis mars 2020. Nous avons continué depuis, une version après l'autre, et elle tourne aujourd'hui sous Rails 8.1, cinq versions majeures plus loin. Depuis les montées de version de septembre 2026, l'ajout au panier prend 0,3 s au lieu de 3 s.

### Un ajout au panier qui n'échoue plus

Chaque ajout au panier lançait en cascade la mise à jour du stock, le lancement de la production et l'envoi des emails, et quand cette cascade prenait trop de temps le client ou le vendeur voyait une erreur. Nous avons d'abord couvert ce code par des tests automatisés, puis nous avons sorti cette logique de l'ajout au panier pour l'exécuter dans des tâches de fond. Les erreurs que rencontraient les clients et les vendeurs sont passées de 2 % à zéro. Nous avons fait ce travail sur le panier en 2021.

### Une boutique en ligne séparée du back-office

En 2022 OR DU MONDE a voulu refaire sa boutique pour la moderniser. Nous avons conçu et développé la nouvelle boutique en Next.js, découplée du backend Spree Commerce : elle est en production depuis mars 2023 et elle dépasse 500 000 requêtes par jour en pointe.

Nous travaillons aussi sur sa vitesse : le temps de réponse moyen de l'API produit, qui alimente chaque page produit, est passé de 2,7 s en mars 2024 à moins de 300 ms depuis 2025, grâce à un cache et au précalcul des données les plus lourdes. Sur ordinateur, les scores Lighthouse des pages de la boutique sont passés entre octobre et décembre 2026 de 68 à 96 selon la page à une fourchette de 96 à 99 sur 100, car nous avons travaillé sur le prérendu des pages, sur le chargement des médias et sur la quantité de JavaScript au premier affichage.

### Un prix recalculé au cours des métaux

Le client compose son bijou en choisissant le métal, la pierre, la gravure et la taille, et le configurateur recalcule le prix à partir du cours des métaux et du barème des diamants. Il peut ensuite payer par carte bancaire, en plusieurs fois ou par virement et retirer sa commande en boutique.

### Les outils de l'atelier et des boutiques

La même application sert aux équipes d'OR DU MONDE. Les vendeurs des boutiques y saisissent leurs commandes, l'atelier y suit les pièces et les prestations commandées aux fournisseurs, de l'envoi au contrôle à la réception, et le stock y est tenu boutique par boutique avec les transferts entre boutiques. Côté comptabilité, elle produit les avoirs et les exports comptables et elle contrôle la TVA.

### Une plateforme sous notre responsabilité

La plateforme est en production sous notre responsabilité depuis 2019. Nous la surveillons, nous assurons les sauvegardes et les restaurations et nous l'avons installée sur un nouveau serveur en 2024.

[Reprise d'application](/reprise-application) · [Maintenance et support](/maintenance-et-support) · [Développement e-commerce](/e-commerce)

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

## Ce que notre client en dit

> Un grand plaisir de travailler avec François et Antoine, une équipe pointue, efficace, disponible, pour un code de très belle qualité et durable.
> Je recommande fortement leurs services.

Sacha Pavan, CTO d'OR DU MONDE

> Composant : `testimonial`, variante single.

## Un premier appel gratuit

Si votre boutique en ligne repose sur une application qu'il faut reprendre ou faire évoluer dans la durée, nous serions très heureux d'en discuter avec vous lors d'un premier appel gratuit.

[Réserver un appel](/contact)

> Composant : `cta-banner`.
