---
slug_fr: /labo
slug_en: /en/lab
title: The Khawa Technology lab · our projects with AI agents
description: We try out AI agents on our own projects, such as a tool that analyzes our recording takes, and we share here what we learn from them.
requete_principale: lessons learned developing with AI agents
requetes_secondaires: [parallel AI agents, Max for Live device audio analysis, vibe coding lessons learned]
h1: The lab, what we build for ourselves and what we learn there
schema: [CollectionPage, BreadcrumbList]
---

# The lab, what we build for ourselves and what we learn there

Khawa Technology is a web development company founded in 2016 by François Koessler and Antoine Henry, based in Souffelweyersheim near Strasbourg and in La Rochelle, France. Like many fellow developers, we first test the ways of working with AI agents on our own projects. This page presents these projects, what they taught us and where they stand.

What we learn here then serves our clients: the automatic code review, the documentation kept up to date and the agents in parallel come from these projects, and we can set them up in your team.

[Agentic workflows](/en/agentic-workflows)

> Composant : `hero`, variante page.

## Our projects

### Take 47

Take 47 is a prototype for our own recordings: it analyzes each take and places markers on the defects, such as the crackle of a badly plugged cable or an electrical hum, to help tell bad takes from good ones. It is a Max for Live device whose first version has been running in Ableton Live since November 2026, and AI agents write the detectors and their tests.

What we learned: the expected results of the tests have to come from a person. We listen to excerpts of a few seconds on headphones, blind, and our verdicts become the expected results of the tests, because if AI writes the code and also derives the expected result from what that code produces, the tests pass every time and prove nothing.

Status: prototype under construction.

[Labels and studios](/en/labels-and-studios)

### Agents that develop in parallel

We have several agents work at the same time, each on its own task. To keep track of what each one does we use herdr, a terminal multiplexer designed for AI agents, and we wrote a script that gives each task its own database and its own port.

What we learned: writing code got much faster but code review and verification remain bottlenecks. On our own projects an automatic code review now runs on every change.

Status: in progress, we use it every day.

### The opinion of several models on the same piece of work

On a side project where AI helps us mix music tracks, after each change to the mix the main agent asks models from different providers to compare the before and the after blind, and each one votes. For this we use T3 Code, an open source interface that drives the agents already installed on the machine.

What we learned: asking different models for their opinion is useful when the level of confidence is low, provided their votes are not taken at face value. Before each listen, the model that listens to the files goes through a check whose answer we know, for example two identical files, and it has happened that a model passed only one check in ten. So it is always our own ear that has the last word.

Status: in progress.

### Rep du Jour

Rep du Jour is an Android application in development. Its code is written by AI agents in a language the project's developer had never used, from a product spec and rules set at the start: an architecture defined upfront and tests written before the code and then run on every change, including in an emulator.

What we learned: the limit is the developer's imagination and their ability to clearly express the product need.

Status: in development.

### Antisèche

Antisèche is an Android application we are building. It is an assistant that lets you add tasks to lists or to a calendar by voice, manage your lists and build new habits. We also built, in Rust, the relay server that passes voice commands between the application and the AI models, with a small telemetry layer.

What we learned: we were both interested in Rust because it is fast, uses little memory and is reliable thanks to its type system, but we found it inelegant to write. Now that AI agents write the code, that is no longer an obstacle.

Status: being published on the Play Store.

> Composant : `project-card` en grille, cinq cartes, chacune avec son `status-badge`.

## A free first call

If one of these topics connects with a project you have in mind, we'd be very happy to talk about it on a free first call.

[Book a call](/en/contact)

> Composant : `cta-banner`.
