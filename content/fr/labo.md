---
slug_fr: /labo
slug_en: /en/lab
title: Le labo de Khawa Technology · nos projets avec des agents IA
description: Nous testons les agents IA sur nos propres projets, comme un outil qui analyse nos prises son, et nous racontons ici ce que nous en apprenons.
requete_principale: retour d'expérience développement avec agents IA
requetes_secondaires: [agents IA en parallèle, device Max for Live analyse audio, vibe coding retour d'expérience]
h1: Le labo, ce que nous construisons pour nous-mêmes et ce que nous y apprenons
schema: [CollectionPage, BreadcrumbList]
---

# Le labo, ce que nous construisons pour nous-mêmes et ce que nous y apprenons

Khawa Technology est une société de développement web fondée en 2016 par François Koessler et Antoine Henry, basée à Souffelweyersheim près de Strasbourg et à La Rochelle. Comme beaucoup d'autres confrères développeurs, nous testons d'abord sur nos propres projets les façons de travailler avec les agents IA. Cette page présente ces projets, ce qu'ils nous ont appris et où ils en sont.

Ce que nous apprenons ici sert ensuite à nos clients : la revue de code automatique, la documentation tenue à jour et les agents en parallèle viennent de ces projets, et nous pouvons les mettre en place dans votre équipe.

[Workflow agentique](/workflow-agentique)

> Composant : `hero`, variante page.

## Nos projets

### Take 47

Take 47 est un prototype pour nos propres enregistrements : il analyse chaque prise et pose des marqueurs sur les défauts, comme le grésillement d'un câble mal branché ou un bourdonnement électrique, pour aider à distinguer les mauvaises prises des bonnes. C'est un device Max for Live dont une première version tourne dans Ableton Live depuis novembre 2026, et ce sont des agents IA qui écrivent les détecteurs et leurs tests.

Ce que nous avons appris : les résultats attendus des tests doivent venir d'une personne. Nous écoutons au casque des extraits de quelques secondes, à l'aveugle, et nos verdicts deviennent les résultats attendus des tests, car si l'IA écrit le code et tire aussi le résultat attendu de ce que ce code produit, les tests passent à tous les coups et ne prouvent rien.

Statut : prototype en construction.

[Labels et studios](/labels-et-studios)

### Des agents qui développent en parallèle

Nous faisons travailler plusieurs agents en même temps, chacun sur sa tâche. Pour suivre ce que fait chacun nous utilisons herdr, un multiplexeur de terminal pensé pour les agents IA, et nous avons écrit un script qui donne à chaque tâche sa propre base de données et son propre port.

Ce que nous avons appris : l'écriture du code s'est beaucoup accélérée mais la revue de code et les vérifications restent des goulots d'étranglement. Sur nos propres projets une revue de code automatique passe désormais sur chaque modification.

Statut : en cours, nous nous en servons tous les jours.

### L'avis de plusieurs modèles sur un même travail

Sur un side project où l'IA nous aide à mixer des morceaux de musique, l'agent principal demande après chaque modification du mix à des modèles de fournisseurs différents de comparer l'avant et l'après à l'aveugle, et chacun vote. Nous utilisons pour cela T3 Code, une interface open source qui pilote les agents déjà installés sur la machine.

Ce que nous avons appris : demander l'avis de modèles différents est utile quand le niveau de confiance est faible, à condition de ne pas prendre leurs votes pour argent comptant. Avant chaque écoute, le modèle qui écoute les fichiers passe un contrôle dont nous connaissons la réponse, par exemple deux fichiers identiques, et il est arrivé qu'un modèle ne réussisse qu'un contrôle sur dix. C'est donc toujours notre oreille qui a le dernier mot.

Statut : en cours.

### Rep du Jour

Rep du Jour est une application Android en développement. Son code est écrit par des agents IA dans un langage que le développeur du projet n'avait jamais pratiqué, à partir d'une spec produit et de règles fixées au départ : une architecture définie en amont et des tests écrits avant le code puis lancés à chaque modification, y compris dans un émulateur.

Ce que nous avons appris : la limite est l'imagination du développeur et sa capacité à exprimer clairement le besoin produit.

Statut : en développement.

### Antisèche

Antisèche est une application Android que nous développons. C'est un assistant qui permet d'ajouter à la voix des tâches dans des listes ou dans un calendrier, de gérer ses listes et de prendre de nouvelles habitudes. Nous avons aussi développé en Rust le serveur relais qui transmet les commandes vocales entre l'application et les modèles d'IA, avec une petite couche de télémétrie.

Ce que nous avons appris : Rust nous intéressait tous les deux car il est rapide, économe en mémoire et fiable grâce à son système de types, mais nous le trouvions peu élégant à écrire. Maintenant que ce sont des agents IA qui écrivent le code, ce n'est plus un obstacle.

Statut : en cours de publication sur le Play Store.

> Composant : `project-card` en grille, cinq cartes, chacune avec son `status-badge`.

## Un premier appel gratuit

Si l'un de ces sujets rejoint un projet que vous avez en tête, nous serions très heureux d'en discuter avec vous lors d'un premier appel gratuit.

[Réserver un appel](/contact)

> Composant : `cta-banner`.
