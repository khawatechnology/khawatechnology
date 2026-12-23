---
slug_fr: /realisations/direct-market
slug_en: /en/case-studies/direct-market
title: Direct Market · une marketplace sur mesure pour une startup
description: Direct Market, startup sans profil technique, a levé 1,7 M€ sur la base de la marketplace entre producteurs et hypermarchés que nous avons développée.
requete_principale: développement d'une marketplace sur mesure pour une startup
requetes_secondaires: [développement d'un MVP pour une startup sans associé technique, marketplace Spree Commerce sur mesure, moteur de frais et de commissions pour marketplace]
h1: Direct Market a levé 1,7 M€ sur la base de la marketplace que nous lui avons livrée
schema: [Article]
secteur: marketplace entre producteurs locaux et hypermarchés
periode: d'octobre 2018 à décembre 2021
role: développement de la plateforme à la place d'une équipe technique qui n'existait pas encore en interne
---

# Direct Market a levé 1,7 M€ sur la base de la marketplace que nous lui avons livrée

Direct Market a levé 1,7 M€ sur la base du logiciel que nous lui avons livré, et en mai 2021 sa marketplace comptait 300 producteurs, 2 000 produits référencés et 10 000 commandes passées.

Khawa Technology est une société de développement logiciel fondée en 2016 par François Koessler et Antoine Henry, basée à Strasbourg et à La Rochelle. D'octobre 2018 à décembre 2021 nous avons développé cette marketplace entre producteurs locaux et hypermarchés pour une startup strasbourgeoise qui n'avait aucun profil technique en interne.

> Composant : `case-hero`.

## Les résultats

| Repère | Légende | Détail | Nature |
|---|---|---|---|
| 1,7 M€ | Levés par Direct Market | Sur la base de la marketplace que nous lui avons livrée | croissance du client |
| 300 | Producteurs sur la marketplace de Direct Market | En mai 2021, sur la plateforme que nous avions développée | volume |
| 2 000 | Produits référencés sur la marketplace de Direct Market | En mai 2021 | volume |
| 10 000 | Commandes passées sur la marketplace de Direct Market | En mai 2021 | volume |

La levée de fonds est le chiffre de Direct Market : la startup l'a obtenue sur la base du logiciel livré. Avec cette plateforme elle a aussi signé ses premiers clients, dont Monoprix, Carrefour et Auchan.

[Toutes nos réalisations et leurs résultats](/realisations)

> Composant : `stat-row`, quatre cases, suivi d'une `prose-section`.

## Le contexte

Direct Market était une startup strasbourgeoise incubée au SEMIA. Elle voulait faciliter l'approvisionnement des hypermarchés en produits locaux en les mettant en relation avec les producteurs autour d'eux, et elle n'avait aucun profil technique en interne. Il lui fallait une première version de sa plateforme pour matérialiser son idée et signer ses premiers clients.

Elle pensait partir du logiciel libre Open Food Network. Nous avons estimé que cela irait plus vite pour la première version mais que cela la bloquerait à long terme, car le fonctionnement de ce logiciel n'était pas celui qu'elle voulait, et nous avons construit l'application sur Spree.

> Composant : `prose-section`.

## Ce que nous avons fait

Nous avons livré la première version clé en main puis nous avons fait évoluer la plateforme jusqu'en décembre 2021, à la place d'une équipe technique qui n'existait pas encore en interne.

### Un catalogue par hypermarché

Chaque hypermarché connecté voyait un catalogue sur mesure, limité aux producteurs situés autour de lui.

### Un moteur de frais et de commissions

Direct Market gérait aussi la logistique, et à chaque ajout au panier l'application calculait les frais d'enlèvement, de préparation et de livraison ainsi que la commission, chacun avec sa TVA, et le détail restait lisible ligne par ligne. Ces frais étaient configurables et chaque calcul était enregistré, pour qu'un changement ultérieur du catalogue ou de la configuration ne modifie pas une commande déjà passée.

### La facturation au nom des producteurs

L'application émettait les factures et les avoirs au nom et pour le compte des producteurs, ainsi que les factures de logistique et de service de Direct Market. En cas de retour, l'avoir portait sur les produits seulement, sans rembourser les frais logistiques ni la commission.

### La clôture de chaque cycle de vente

La vente se faisait par cycles et à la clôture de chaque cycle l'application validait les commandes puis elle générait et envoyait les documents comptables et logistiques, dont les bons de commande des producteurs et les bons d'enlèvement et de livraison des transporteurs.

### La passation

Nous avons passé la main quand Direct Market a monté sa propre équipe technique. La startup a fermé en 2025, faute de succès commercial.

[Développement SaaS](/saas)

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

## Un premier appel gratuit

Si vous avez une idée de marketplace ou d'application et pas d'équipe technique pour la construire, nous serions très heureux d'en discuter avec vous lors d'un premier appel gratuit.

[Réserver un appel](/contact)

> Composant : `cta-banner`.
