---
slug_fr: /realisations/kelvin
slug_en: /en/case-studies/kelvin
title: Kelvin · bot WhatsApp, API partenaires et financement
description: Kelvin, startup de la Station F, nous a confié trois missions depuis 2024. Le bot WhatsApp que nous avons développé lui a fait signer de nouveaux clients.
requete_principale: étude de cas développement SaaS au sein d'une équipe
requetes_secondaires: [développeur Ruby on Rails pour une startup SaaS, développement d'un bot WhatsApp sur mesure, API pour les partenaires d'un SaaS]
h1: Pour Kelvin, un bot WhatsApp qui lui a fait signer de nouveaux clients, puis deux autres missions
schema: [Article]
secteur: rénovation énergétique des bâtiments
periode: trois missions depuis 2024
role: développement au sein de l'équipe technique
---

# Pour Kelvin, un bot WhatsApp qui lui a fait signer de nouveaux clients, puis deux autres missions

Kelvin a signé de nouveaux clients grâce à un nouveau canal, le bot WhatsApp que nous avons développé en 2024 : il guidait les particuliers pour photographier et filmer leur logement et il comptait une cinquantaine de chats actifs par jour en fin de mission.

Khawa Technology est une société de développement web fondée en 2016 par François Koessler et Antoine Henry, basée à Souffelweyersheim près de Strasbourg et à La Rochelle. Kelvin, startup de la Station F qui génère des plans de rénovation énergétique, a fait appel à nous trois fois depuis 2024.

> Composant : `case-hero`.

## Le résultat

| Repère | Légende | Détail | Nature |
|---|---|---|---|
| 50 | Chats actifs par jour, environ, sur le bot WhatsApp de Kelvin | En fin de mission, en 2024. Ce nouveau canal que nous avons développé lui a fait signer de nouveaux clients | notre travail |

Kelvin nous a ensuite confié deux autres missions, de novembre 2024 à janvier 2025 puis d'avril à juin 2026.

[Toutes nos réalisations et leurs résultats](/realisations)

> Composant : `stat-row`, une case, suivi d'une `prose-section`.

## Le contexte

Kelvin est une startup de la Station F qui travaille dans la rénovation énergétique des bâtiments. Elle génère des plans de travaux à partir des données qu'elle collecte sur chaque logement, comme son diagnostic de performance énergétique ou des photos satellite.

Son équipe technique a fait appel à nous pour mettre en ligne et tester plus vite de nouvelles fonctionnalités. Nous avons travaillé au sein de cette équipe, sous la direction de son CTO, avec ses outils et sa méthode, Shape Up : l'équipe produit écrivait le besoin, nous le découpions en tâches qui se testaient et se mettaient en production une par une, et nous proposions une version plus simple quand le besoin ne tenait pas dans le temps prévu.

> Composant : `prose-section`.

## Ce que nous avons fait

### De février à juillet 2024, un bot WhatsApp pour photographier les logements

Quand un particulier avait fait une simulation et voulait un plan de travaux plus précis, le bot ouvrait une conversation WhatsApp avec ce que Kelvin savait déjà de son logement et il le guidait pour photographier et filmer ses murs et ses fenêtres. Les photos et les vidéos arrivaient ensuite dans le back-office pour amorcer le projet de rénovation.

Kelvin avait deux exigences : ne perdre aucun message, même en cas de problème réseau, et pouvoir changer le parcours du bot sans casser les conversations en cours. Chaque message reçu était donc enregistré avant tout traitement et chaque étape pouvait être rejouée seule en cas d'erreur. Nous avons aussi ajouté un mode manuel, pour que l'équipe opérationnelle de Kelvin reprenne la main sur une conversation.

En fin de mission le bot comptait une cinquantaine de chats actifs par jour, et ce nouveau canal a fait signer de nouveaux clients à Kelvin. Pendant cette première mission nous avons aussi développé la gestion de plusieurs scénarios de rénovation pour un même logement.

### De novembre 2024 à janvier 2025, la plateforme ouverte aux partenaires

Kelvin voulait que ses partenaires puissent se servir de sa plateforme depuis leurs propres outils. Nous avons ajouté de nouveaux points d'entrée à son API, avec leur documentation, pour qu'un partenaire puisse rechercher un diagnostic de performance énergétique, créer une simulation, lire et modifier les données d'un logement et récupérer son état avant et après travaux. Comme une simulation prend du temps, nous avons conçu des opérations asynchrones : le partenaire lance le calcul, reçoit une réponse tout de suite et vient lire le résultat quand il est prêt.

Nous avons aussi développé une carte intégrable dans le site des partenaires, et l'envoi des leads vers l'API d'un partenaire avec un journal des appels.

### D'avril à juin 2026, le financement des travaux

Chez Kelvin, chaque équipe configure les aides (Éco-PTZ, MaPrimeRénov' par geste, CEE) et ses partenaires de financement, et le simulateur affiche le financement mensuel de chaque scénario de travaux. Pour les CEE, les certificats d'économies d'énergie, nous avons développé les grilles de prix configurables, la part reversée au client et le dossier avec son attestation en PDF. Une simulation peut aussi être partagée avec une autre équipe, sur invitation.

Pendant cette mission nous avons participé à la rédaction des règles données aux agents IA de l'équipe, pour la génération de migrations et la revue de code.

[Développement SaaS](/saas)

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

## Ce que notre client en dit

> François et Antoine sont des développeurs freelance en Ruby on Rails d'une compétence exceptionnelle, qui ont joué un rôle crucial dans la livraison de fonctionnalités de haute qualité à nos clients.
> Collaborant étroitement avec notre équipe d'experts pendant plusieurs mois, il se sont parfaitement intégrés.
> Ils ont démontré une capacité remarquable à répondre aux exigences de qualité de notre équipe tout en maintenant une rapidité d'exécution nécessaire.
> Ils se distinguent par leur expertise et leur capacité à proposer des solutions sur mesure, parfaitement adaptées à nos besoins.
> Je les recommande chaleureusement et avec la plus grande confiance.

Guillaume Sempe, CTO de Kelvin

> Composant : `testimonial`, variante single.

## Un premier appel gratuit

Si votre équipe a besoin de renfort pour livrer une fonctionnalité ou pour ouvrir votre application SaaS à vos partenaires, nous serions très heureux d'en discuter avec vous lors d'un premier appel gratuit.

[Réserver un appel](/contact)

> Composant : `cta-banner`.
