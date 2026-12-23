---
slug_fr: /methode
slug_en: /en/how-we-work
title: Notre méthode · développement web assisté par IA · Khawa
description: Vous échangez directement avec la personne qui développe votre application, qui fait écrire le code par des agents IA et relit chaque ligne.
requete_principale: développement web assisté par IA
requetes_secondaires: [agence de développement avec IA, développement web au forfait, audit d'application web]
h1: Comment nous travaillons, à deux et avec des agents IA
schema: [ProfessionalService, FAQPage, BreadcrumbList]
---

# Comment nous travaillons, à deux et avec des agents IA

Khawa Technology est une société de développement web fondée en 2016 par François Koessler et Antoine Henry, basée à Strasbourg et à La Rochelle. Vous échangez directement avec la personne qui développe votre application, du premier appel à la mise en production. Toute prestation commence par un audit de votre application, ou par un cadrage si vous partez d'une idée.

Nous sommes responsables techniques de la plateforme e-commerce d'OR DU MONDE depuis 2019 et Kelvin, startup de la Station F, a fait appel à nous trois fois depuis 2024. Entre 2018 et 2021 nous avons développé pour Direct Market, une startup sans profil technique en interne, la marketplace sur la base de laquelle elle a levé 1,7 M€.

[Réserver un premier appel gratuit](/contact)

> Composant : `hero`, variante page.

## Vous échangez avec la personne qui développe

Dans une agence, votre projet passe de main en main : un chef de projet recueille le besoin, un designer dessine les écrans, des développeurs codent. À chaque relais de l'information se perd et tout cela a un coût.

Avec nous, vous échangez directement avec la personne qui développe, du besoin à la mise en production : specs, design, développement, tests, documentation et déploiement. Votre projet est suivi par François ou Antoine, et nous le connaissons tous les deux assez bien pour nous relayer.

Si vous avez une équipe, nous nous intégrons à votre organisation et à vos outils et nous prenons en charge des fonctionnalités de la spec à la mise en production. Vous suivez l'avancement dans vos tickets. Chez Kelvin nous avons travaillé au sein de l'équipe technique, avec sa méthode Shape Up.

Si vous partez de zéro, ou si vous cherchez un responsable technique pour votre projet web existant, nous clarifions le besoin avec vous puis nous partons sur la solution la plus adaptée. Pour Direct Market nous avons travaillé à la place d'une équipe technique qui n'existait pas encore, et chez OR DU MONDE nous sommes responsables techniques de la plateforme e-commerce depuis 2019.

[L'étude de cas Kelvin](/realisations/kelvin) · [L'étude de cas Direct Market](/realisations/direct-market) · [L'étude de cas OR DU MONDE](/realisations/or-du-monde)

> Composant : `prose-section`, avec `handoff-diagram`.

## Des agents IA écrivent le code et nous gardons les décisions techniques

À deux ce n'était pas tenable tant qu'il fallait écrire chaque ligne nous-mêmes. Désormais des agents IA écrivent le code et nous restons maîtres des décisions techniques : nous fixons l'architecture, relisons chaque ligne de code et mettons en place des tests automatisés.

Les agents travaillent à partir de nos specs et de règles courtes et précises, et ce qu'ils produisent passe par les tests automatisés et par notre relecture. Nous restons responsables de chaque ligne qui entre dans votre dépôt.

Comme ce sont les agents qui écrivent le code, nous pouvons aussi choisir plus librement le langage en fonction du besoin. Nous développons surtout en Ruby on Rails et TypeScript, et nous pouvons développer en Rust un service qui doit être très rapide ou économe en mémoire. Avec Rust le compilateur rattrape une partie des erreurs des agents avant même les tests.

Nous utilisons ces agents tous les jours sur nos projets, y compris chez nos clients. Chez Kelvin, en 2026, nous avons aussi participé à la rédaction des règles données aux agents IA de l'équipe.

[Workflow agentique](/workflow-agentique)

Sur votre projet l'IA n'est utilisée qu'avec votre accord, l'entraînement sur les données est désactivé et aucune information confidentielle n'est envoyée.

> Composant : `prose-section`, puis `callout` info pour la phrase sur les données.

## Ce que vous pouvez voir et vérifier

Ces pratiques sont les nôtres depuis la création de Khawa Technology en 2016.

### Une relecture par un second développeur

Chaque modification est relue par un second développeur avant d'être intégrée à votre application.

### Des tests automatisés

Nous écrivons des tests automatisés qui rejouent les parcours importants de votre application à chaque modification. Chez OR DU MONDE, nous avons d'abord couvert l'ajout au panier par des tests puis nous avons réorganisé son code, et les erreurs que rencontraient les clients et les vendeurs sont passées de 2 % à zéro.

### L'accès à votre dépôt git et la propriété du code

Vous avez accès au dépôt git de votre projet pendant toute la prestation et vous y voyez chaque modification. Vos comptes d'hébergement et votre dépôt de code restent à votre nom. Une fois le code livré et la prestation réglée, la propriété du code vous est transférée.

> Composant : `prose-section` pour l'introduction, puis `offer-card-grid`, trois `offer-card`.

## Les quatre étapes d'une prestation

Ces quatre étapes sont les mêmes pour une petite demande que pour un projet plus long.

### 1. Un premier appel gratuit

Vous nous présentez votre projet et nous vous disons si nous sommes les bonnes personnes pour vous aider. L'appel dure de 15 à 30 minutes.

Si nous ne sommes pas le bon choix, nous vous le disons pendant cet appel. Nous reprenons et maintenons des applications en Ruby on Rails et en JavaScript ou TypeScript (Next.js, React), pas dans d'autres technologies. Après l'appel nous vous donnons le montant de l'étape suivante.

### 2. Un audit, ou un cadrage si vous partez d'une idée

C'est un premier contrat ensemble, court et au forfait. Nous apprenons à travailler ensemble et il vous est utile sans vous lier à une prestation plus longue et plus coûteuse. L'audit et le cadrage durent chacun une journée.

Nous commençons toujours par là car nous ne faisons pas de dépannage ponctuel sur une application que nous ne connaissons pas. L'audit couvre l'état actuel de votre application et la détection de la dette technique, et il vous livre une liste de recommandations et de premières actions à réaliser, en fonction de vos objectifs. En 2017, Visorando nous a confié l'audit de son code, avec des recommandations et des exemples de refactorisation.

Quand il n'y a pas encore de code, l'audit est remplacé par un cadrage de votre idée. Le cadrage vous livre la liste des fonctionnalités de la première version, classées par priorité, avec une proposition au forfait pour la développer. Pour un workflow agentique, ce premier contrat est un état des lieux des pratiques de votre équipe, et pour une automatisation IA c'est le choix de la tâche à traiter en premier.

### 3. Vous décidez de la suite

Vous êtes libre de continuer avec nous ou non.

L'audit ou le cadrage est un contrat à lui seul et il ne vous engage pas sur la prestation qui suit.

### 4. La prestation, au forfait

Nous travaillons au forfait et nous n'affichons pas de prix car chaque projet et chaque client est différent : le montant est établi à partir de l'audit.

Si vous avez une équipe, le forfait porte sur une fonctionnalité ou sur un cycle. Pour la maintenance aussi nous travaillons au forfait. Ce que nous prenons en charge et le délai de réponse sont fixés dans le contrat, et une astreinte les nuits et les week-ends peut s'y ajouter.

[Reprise d'application](/reprise-application) · [Maintenance et support](/maintenance-et-support)

> Composant : `process-steps`, variante détaillée, quatre étapes.

## Ce que nos clients en disent

> François et Antoine sont des développeurs freelance en Ruby on Rails d'une compétence exceptionnelle, qui ont joué un rôle crucial dans la livraison de fonctionnalités de haute qualité à nos clients.
> Collaborant étroitement avec notre équipe d'experts pendant plusieurs mois, il se sont parfaitement intégrés.
> Ils ont démontré une capacité remarquable à répondre aux exigences de qualité de notre équipe tout en maintenant une rapidité d'exécution nécessaire.
> Ils se distinguent par leur expertise et leur capacité à proposer des solutions sur mesure, parfaitement adaptées à nos besoins.
> Je les recommande chaleureusement et avec la plus grande confiance.

Guillaume Sempe, CTO de Kelvin

> Le travail réalisé par Khawa Technology a été de grande qualité.
> J'ai particulièrement apprécié la réactivité et la qualité du reporting, vraiment très sérieux.
> Ces aptitudes à conduire des développements efficaces, rigoureux, documentés et en bonne interaction avec le reste de l'équipe m'incite à chaudement les recommander.

Guillaume Ebelmann, Président de WhiteQuest

[Toutes nos réalisations et leurs résultats](/realisations)

> Composant : `testimonial-list`, liste.

## Questions fréquentes

> Composant : `faq-accordion`.

### Qui sera notre interlocuteur ?

La personne qui développe votre application, du premier appel à la mise en production. Votre projet est suivi par François ou Antoine, et nous le connaissons tous les deux assez bien pour nous relayer.

### Est-ce une IA qui écrit notre application ?

Désormais des agents IA écrivent le code et nous restons maîtres des décisions techniques : nous fixons l'architecture, relisons chaque ligne de code et mettons en place des tests automatisés. Nous restons responsables de chaque ligne qui entre dans votre dépôt.

### Que deviennent nos données quand vous utilisez l'IA ?

Sur votre projet l'IA n'est utilisée qu'avec votre accord, l'entraînement sur les données est désactivé et aucune information confidentielle n'est envoyée. Ce que les agents produisent passe ensuite par les tests automatisés et par notre relecture.

### Peut-on s'arrêter après l'audit ?

Oui, vous décidez de la suite et vous êtes libre de continuer avec nous ou non. L'audit est un premier contrat court et au forfait, qui ne vous engage pas sur la prestation qui suit.

### Combien coûte un projet ?

Nous travaillons au forfait et nous n'affichons pas de prix car chaque projet et chaque client est différent : le montant est établi à partir de l'audit. Le montant de l'audit vous est donné après le premier appel.

### Pouvez-vous travailler avec notre équipe et nos outils ?

Oui, nous nous intégrons à votre organisation et à vos outils, comme nous l'avons fait chez Kelvin au sein de l'équipe technique. Dans ce cas le forfait porte sur une fonctionnalité ou sur un cycle, et vous suivez l'avancement dans vos tickets.

## Un premier appel gratuit

Si cette façon de travailler vous convient et que vous avez une boutique en ligne ou une application à faire évoluer, nous serions très heureux d'en discuter avec vous lors d'un premier appel gratuit.

[Réserver un appel](/contact)

> Composant : `cta-banner`.
