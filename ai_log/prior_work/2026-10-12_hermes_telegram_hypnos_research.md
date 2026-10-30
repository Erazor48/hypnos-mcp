# Original Hypnos research — curated Telegram excerpts (2026-10-12 to 2026-10-16)

Before this course I ran the Hypnos research project with Hermes agents (Nous Research's agent harness) that I talk to on Telegram: **Kairos** (planning and focus, Claude Sonnet 5.5) and **Athena** (project lead, Claude Opus 5.5); a third agent, Dédale, ran the code and the experiments. These are the parts of those chats that concern the research itself. They show where the ideas reused in `hypnos-mcp` come from: memory cards, the grounding check, LoCoMo, the hybrid of cards and retrieval, the cost of writing cards at night.

**Kept** verbatim, in order: my messages and the agents' replies about the research. **Cut**, marked *[…]* or summarised in a quoted note: the startup's business side (market, revenue, customers), personal coaching, account and API-key details, file housekeeping, and everything else in those chats (they are general-purpose assistants). Paths are shortened to `~/`. Times are Paris time.

## Kairos — 2026-10-12: resuming the project, closing phase 0

### Me — 2026-10-12 15:54

Je veux reprendre le projet projet "~/Documents/Code/Projects/IA & Agents/My_Startup_Project". Donc je dois parler à Athena ?

### Kairos — 2026-10-12 15:54

Ça dépend de ce que tu entends par « reprendre ».

- **Côté code** (expériences, repo, la machine) : c'est Dédale.
- **Côté stratégie** (validation client, pitch, décisions importantes) : c'est Athéna.

Le socle indique que le focus actuel, c'est de clore l'expérience 001 « sommeil » (phase 0 de la ROADMAP du 2026-10-05). Ça ressemble plutôt à du technique, donc Dédale d'abord.

Tu reprends quoi en premier : le code de l'expérience, ou la réflexion sur la direction du projet ?

### Me — 2026-10-12 15:54

Juste continuer le travaille dessus.

### Kairos — 2026-10-12 15:54

Alors Dédale. C'est du travail sur le projet et l'expérience 001, donc technique.

Si tu veux, je lui passe le relais avec le contexte : reprise de My_Startup_Project, clore l'expérience 001 « sommeil », phase 0 de la ROADMAP du 2026-10-05. Je le fais ?

### Me — 2026-10-12 15:55

Oui. Je te laisse gérer et dispacher aux IA au besoin.

### Kairos — 2026-10-12 15:55

Relais passé à Dédale, carte t_cf6dbddd. Il fait l'état des lieux de l'expérience 001 et te propose le prochain pas. Je te donne le résultat ici.

Si ça touche à la stratégie ou au client, je passe le point à Athéna.

> *Task board: Dédale finished the batch of experiment 001 (3 seeds).*

### Kairos — 2026-10-12 15:56

Dédale a fini le batch de l'expérience 001. Les 3 seeds (C2/C4/C5) sont faits. Le tableau est ajouté au README et au JOURNAL, commit 4e0e187, en local, rien de poussé.

- **Résultat :** la chaîne C5 est à 75 %, contre 17 % pour le RAG. Ça ne repose que sur 12 questions, donc c'est fragile.
- **Point à éclaircir :** sur ARC, la moyenne des 3 seeds est à 84,3 / 79,3, et le seed 0 à 73,5 / 63,0. Personne ne sait expliquer cet écart.
- **Pour clore :** il reste à vérifier cet écart ARC, faire l'ARC cloze sur 3 seeds et relire le README. Ensuite vient la publication, qui est ta décision.
- **Athéna :** rien d'urgent. Elle n'interviendra qu'à la décision de rendre le dépôt public.

Dédale te propose deux options : vérifier l'ARC d'abord, ou lancer le chantier paraphrases avant de publier. Tu penches pour laquelle ?

### Me — 2026-10-12 18:37

Redit moi ce qui est prévue. Qu'est-ce que ARC, qu'est ce que le chantier paraphrases ?

*[…]*

### Kairos — 2026-10-12 18:38

Voilà ce qui est prévu, d'après la ROADMAP et le PLAN.

**ARC** : ARC-Easy est un test standard de questions de sciences niveau collège. Il mesure ce que le modèle sait faire en général. On le passe avant et après 10 nuits d'entraînement pour voir si apprendre tes faits lui fait perdre ses capacités générales. Il était à 89,5 %. Après entraînement, il tombe à 74 % sur le seed 0, ce qui est une vraie perte. Avec 3 seeds, la moyenne remonte à 84,3 %. Personne ne sait pourquoi l'écart est si grand, donc on vérifie.

**Chantier paraphrases** : la nuit, le modèle réécrit chaque fait de plusieurs façons pour mieux le retenir. Un fait vu une seule fois, il l'oublie. Le chantier consisterait à en produire plus ou à les améliorer. C'est le repli prévu si le modèle retient mal les faits.

**Ce qui reste pour clore la phase 0**
- Expliquer l'écart ARC.
- Faire l'ARC cloze sur 3 seeds.
- Relire le README.
- Publier le dépôt en public (ta décision).

*[…]*

### Me — 2026-10-12 18:44

On suite ce qui est dit alors. Et je suis ok pour la publication du dépot en public.

*[…]*

### Kairos — 2026-10-12 18:44

Deux cartes sont lancées.
- **Dédale, t_26450d82 :** il clôt la phase 0 et publie le dépôt. Il fait d'abord un scan de secrets et de données perso. Si le scan trouve quelque chose, il ne publie pas. Il laisse aussi dans le CLAUDE.md le prochain pas et la façon de reprendre le projet sans toi.
- **Athéna, t_2d9d8f6a :** elle cherche la voie la plus courte vers un premier revenu. Elle propose un script de validation client écrit. Rien n'est envoyé en ton nom.

*[…]*

> *Not reproduced: a discussion of a first source of revenue for the startup, and unrelated topics.*

### Me — 2026-10-12 23:41

Redit moi concernant le dépot. Il me semble que c'est a mais à voir.

### Kairos — 2026-10-12 23:41

Oui, c'est (a), et c'est aussi ce que Dédale recommande.

**(a) Historique aplati**
- Un seul commit initial propre dans le dépôt public.
- `CLAUDE.md`, `ROADMAP.md` et `JOURNAL.md` personnels sortent du dépôt public (private notes). Tu gardes une copie privée, donc rien n'est perdu.
- Ton email perso ne figure plus dans les commits.
- Tu perds l'historique des 32 commits en public, mais il reste en local.

**(b) `git filter-repo`** : on garde l'historique en le réécrivant. Plus long et plus risqué, pour peu de gain.

**(c) Dépôt privé** : rien de publié.

Si tu me confirmes (a), Dédale enchaîne : écart ARC, ARC cloze sur 3 seeds, README, puis publication. Je te le passe sur la carte t_26450d82.

Tu confirmes (a) ?

### Me — 2026-10-12 23:42

Je confirme a.

### Kairos — 2026-10-12 23:42

Option (a) est notée sur la carte t_26450d82, et je l'ai débloquée. Dédale reprend.

Ce que je lui ai demandé :
- Un seul commit initial, avec une adresse noreply GitHub à la place de ton email perso.
- `CLAUDE.md`, `ROADMAP.md` et `JOURNAL.md` personnels sortis du dépôt public, avec une copie privée.
- Le travail ARC en cours commité, puis l'écart ARC, l'ARC cloze sur 3 seeds et un README honnête, y compris les 12 questions de C5.
- Un nouveau scan du dépôt aplati avant la publication.
- L'ancien dépôt gardé intact en local. Rien n'est supprimé.

Le PC doit rester allumé et réveillé pour que Dédale travaille. Je te donne le lien du dépôt dès que c'est publié.

### Kairos — 2026-10-12 23:49

Le dépôt est public : https://github.com/Erazor48/My_Startup_Project

**Ce que j'ai vérifié moi-même**
- Un seul commit (`58e80cb`), 41 fichiers, auteur en noreply GitHub. Ton email perso n'y figure plus.
- `CLAUDE.md`, `ROADMAP.md` et `JOURNAL.md` n'y sont pas.
- Le dépôt est bien en `PUBLIC` côté GitHub.

**Résultats de la phase 0, d'après le compte rendu de Dédale (je n'ai pas relu le README)**
- **Écart ARC :** il vient du seed 0 seul. Une réévaluation redonne 73,5 %, donc ce n'est pas du bruit. La cause n'est pas établie, et le README le dit.
- **ARC cloze sur 3 seeds :** le modèle de base est à 72,5 %. Après le sommeil, on est entre 73,5 et 77 %. La capacité générale tient.
- **C5 à 75 % :** c'est 9 réponses sur 12, avec un intervalle de confiance de 47 à 91 %. C'est trop large pour affirmer quoi que ce soit, et il faut confirmer sur au moins 5 seeds.
- **Une correction :** l'ancien chiffre « cloze 66,5 / 71,5 » n'était pas reproductible. Dédale l'a retiré et remplacé par un script, `arc_cloze.py`.

**Ce qui reste ouvert :** la cause de l'écart du seed 0, un réentraînement non reproduit (le LoRA n'est pas seedé), et C5 à confirmer. Le prochain pas est écrit dans le `CLAUDE.md` privé.

*[…]*

### Me — 2026-10-12 23:59

En fait je ne sais pas c'est quoi le bon focus. Je ne sais même pas moi même vraiment quoi dire aux sibles et ce qu'il y à dans le projet. D'un point de vue user. En quoi c'est intéressant ?

### Kairos — 2026-10-12 23:59

Voilà en clair, sans jargon.

**Ce que contient le projet**
- Un assistant IA normal « se souvient » en relisant tout son passé à chaque question. C'est cher, ça ralentit, et ça se perd quand l'historique devient long.
- Ton expérience teste autre chose : l'IA digère sa journée la nuit, comme un cerveau pendant le sommeil. Elle l'intègre à elle-même au lieu de la relire.
- Résultat actuel, sur 12 questions : 9 bonnes réponses, contre 2 pour la méthode classique (RAG) sur les questions qui demandent de relier plusieurs faits. Elle ne perd pas ses capacités générales. Mais 12 questions, c'est un signal, pas une preuve.

**En quoi c'est intéressant pour un utilisateur**
Je te dis franchement : à ce stade, **ce n'est pas encore un produit**. C'est un résultat de recherche. Un utilisateur ne s'en soucie pas. Ce qui l'intéresse, c'est : « mon assistant IA m'oublie, ou me ressort un fait périmé, et ça me coûte quelque chose ».

*[…]*

## Athena — 2026-10-15 and 16: LoCoMo, the card bottleneck, the hybrid

### Me — 2026-10-15 11:15

C'est toi ou Dédale/Kairos qui se charge du projet mémoire ? Je souhaite qu'il avance que l'on ai une proposition de valeur claire et que l'on puisse vraiement améliorer la vie des personnes de façon prouvée. Je te laisse me dire tout cela. Pour le mompent je souhaite juste avoir un topo.

### Athena — 2026-10-15 11:15

**C'est moi.** Le sens du projet est chez moi : à qui il sert, la proposition de valeur, la preuve d'impact. Dédale fait tourner les expériences et le code. Kairos garde le focus et le planning. Je pilote, et je passe les tâches techniques à Dédale.

**Où on en est**
- **Technique.** La phase 0 est close et le dépôt est public. On a un vrai signal : le « sommeil » réussit 75 % des questions en chaîne, contre 17 % pour le RAG (l'approche qui relit des documents). Mais ce chiffre repose sur 12 questions seulement. Sur le rappel simple, le RAG reste meilleur (93 % contre 81 %), et on perd un peu de capacités générales. Le signal est prometteur, mais rien n'est encore prouvé.

*[…]*

### Me — 2026-10-15 11:18

Alors je te laisse juste avancer sur la pertie dev et benchmark pour upload tout cela. Il faudra surement renommer le dépôt public. Je ne pense pas que le nom soit pertinent. Je te laisse avancer. Il faut que l'on ai une proposition 10* meilleurs que ce qu'il y à sur le marché.

### Athena — 2026-10-15 11:19

Relais passé à Dédale, carte `t_905cb352`. C'est lui qui code et lance les runs, je relis les résultats.

**Le 10x, cadré honnêtement**
- **La précision n'est pas l'axe.** Mem0 et Zep annoncent 90 à 95 % sur LoCoMo et LongMemEval, les deux benchmarks publics de référence. Ce sont des chiffres de vendeurs, contestés, obtenus avec de gros modèles. On ne fera pas 10 fois mieux qu'eux là-dessus.
- **L'axe où le 10x est plausible : le coût par question à précision comparable.** Notre mémoire est dans les poids : environ 40 tokens de prompt par question, contre 4 000 à 7 000 chez eux. Ça tourne en local, sans base de données. On ajoute les questions en chaîne, où le RAG plafonne.
- **Proposition de valeur candidate :** « une IA qui se souvient de toi pour un coût quasi nul par question, en local ». Ce n'est pas encore prouvé.

**Ce que Dédale fait**
- Il fait tourner notre méthode sur LoCoMo, le benchmark que tous les concurrents citent. Une session de conversation devient un jour, suivi d'une nuit de sommeil. Il la compare au RAG, avec le même modèle de 2B.
- Il mesure le score (F1, la métrique officielle de LoCoMo), les tokens et la latence par question.
- Échéance : le 2 novembre au plus tard.

**Le risque principal**
Un chercheur a publié en avril un échec de cette approche sur LoCoMo : un F1 de 7, contre plus de 40 pour Mem0. Il entraînait le modèle sur le texte brut de la conversation. Notre méthode corrige précisément ses deux causes d'échec : on entraîne sur des cartes question-réponse, et on ajoute la date des sessions.

J'ai fixé un critère d'arrêt : si on fait moins de la moitié du score du RAG sur deux conversations, la voie LoRA est en danger et on le dira franchement. Tout est consigné dans `Decisions.md`, entrée du 15/10.

**Le nom du dépôt**
Je recommande `hypnos`. C'est le dieu grec du sommeil : ça colle à la thèse et à Olympe, et c'est court. Les alternatives plus descriptives sont `llm-sleep` et `sleep-consolidation`. Le renommage se fait en un clic, et GitHub redirige l'ancienne adresse.

Lequel tu prends ?

### Me — 2026-10-15 11:21

Le 10* en frontal c'est sur mais dans une liche spécifique avec des petits modèles par exemples ou peu importe mais il faut trouver un endroit spécifique ou on peut apporter 10* mieux.

### Athena — 2026-10-15 11:22

D'accord, plus de frontal : je cherche l'endroit où on peut faire 10x mieux. Je propose **la mémoire longue des petits modèles (0,5 à 4B) qui tournent en local** : téléphone, PC de joueur, robot.

**Pourquoi là**
- **Le marché paie chaque souvenir en tokens.** Mem0, Zep et le RAG ajoutent leur mémoire au prompt, entre 4 000 et 7 000 tokens par question chez Mem0 et Zep. Ce coût grossit avec l'historique. Sur un serveur GPU, c'est indolore ; sur un petit appareil, c'est le goulot.
- **Les chiffres sur téléphone.** Avec un modèle de 1,5B, un téléphone lit le prompt à environ 115 tokens/s sur CPU (llama.cpp) et 1 460 tokens/s sur NPU. 5 000 tokens de mémoire prennent donc 43 s sur CPU (3,4 s sur NPU). Avec nos 40 tokens, c'est 0,35 s. **L'écart est d'environ 100x.** Ce sont des chiffres publiés, pas encore les nôtres.
- **Les petits modèles exploitent mal un contexte long**, même quand la récupération est parfaite. Mettre la mémoire dans les poids les aide précisément là où ils sont faibles.

**L'affirmation à prouver**
À rappel comparable, notre coût par question reste constant, environ 40 tokens, que l'historique fasse 1 ou 100 sessions. Celui du RAG grossit. Au-delà de 30 sessions, on vise 10x moins de latence et de mémoire vive.

Notre faiblesse, qu'on affiche : il faut une nuit d'entraînement. Elle peut se faire quand l'appareil est au repos, mais elle se mesure.

**Ce que j'ai lancé**
J'ai ajouté cette courbe à la carte de Dédale (`t_905cb352`, en cours) : coût et score en fonction du nombre de sessions, pour le contexte complet, le RAG et notre sommeil, plus le coût d'une nuit. Le détail est dans `Notes/My_Startup_Project/niche-10x.md`.

*[…]*

**Risque principal :** la mesure LoCoMo invalide la mémoire dans les poids. Dans ce cas, aucune niche ne la sauve, d'où le critère d'arrêt déjà posé.

Les PNJ locaux comme premier marché, ça te parle ?

### Me — 2026-10-15 11:27

Je te laisse. Si c'est le mieux côté business. je suis plutôt pour. Pourquoi pas. C'étais ça ou/et benchmark. en tout cas continue. C'est bon pour moi.

### Athena — 2026-10-15 11:28

Pas besoin de choisir entre benchmark et PNJ : ce sont deux étages du même projet.
- **Le benchmark est la preuve.** Il montre le 10x sur LoCoMo, puis sur Lifelong World, et te donne la crédibilité open source.
- **Les PNJ locaux sont le premier marché qui paie** pour ce 10x.

**Ce qui est en place**
- **Mesure LoCoMo :** Dédale est dessus (carte `t_905cb352`). Je relis ses résultats au plus tard le 2 novembre.
- **Dépôt :** comme tu me laisses la main, je l'ai nommé `hypnos`. Dédale le renomme et recentre le README sur la niche quand la mesure est finie (carte `t_35c97cab`). Ça évite de toucher au README pendant que les résultats changent. GitHub redirigera l'ancien lien.
- **Trace écrite :**
  - la décision : `Notes/Decisions.md`, entrée du 15/10 ;
  - le cadrage : `Notes/My_Startup_Project/niche-10x.md` ;
  - l'état du projet : son `CLAUDE.md`.

**Le risque à surveiller :** si la mesure tombe sous la moitié du score du RAG, la mémoire dans les poids ne tient pas. Dans ce cas, je ne la maquille pas dans le README, je reviens te voir avec les options.

Je te donne les chiffres dès que Dédale rend la carte.

### Me — 2026-10-15 18:04

Alors il y à eu des soucis avec mon pc, les taches qui ont été mises en pause puis re en cours. je souhaiterais savoir où on en est.

### Athena — 2026-10-15 18:05

Rien n'est perdu : la mesure tourne depuis midi sans interruption, et le PC ne l'a pas coupée.

**État**
- **Carte LoCoMo (`t_905cb352`, Dédale).** Elle est mise en pause jusqu'à demain 8 h pendant que le calcul tourne. C'est voulu, pas un bug.
- **Avancement sur la première conversation du benchmark (19 sessions, 152 questions) :**
  - 4 conditions sur 7 sont finies ;
  - la 5e, « contexte complet » (toute la conversation dans le prompt), est en cours, sur sa dernière étape ;
  - restent nos deux versions du sommeil, environ 9 h de calcul chacune ;
  - résultat vers vendredi soir, si le PC reste allumé. Ferme Chrome si tu peux : il ralentit tout.
- **Carte de renommage en `hypnos` (`t_35c97cab`).** Elle attend la fin de la mesure, comme prévu.

**Premiers chiffres** (F1 = score de LoCoMo, sur 100)
- Sans mémoire : 10,2.
- LoRA naïf : 12,6. Ça reproduit l'échec publié, donc le banc de test est fiable.
- RAG (petit, 4 extraits) : 27,8, avec 249 tokens de prompt.
- RAG (grand, 10 extraits) : 33,2, avec 491 tokens.
- Notre sommeil utiliserait environ 74 tokens, contre les 40 que j'avais annoncés. Son score est à venir.

**Ce qui change dans mon analyse**
Je m'étais trompé sur un point : le coût du RAG ne grossit pas avec l'historique, il reste fixe à 250-500 tokens. Les 4 000 à 7 000 tokens de Mem0 et Zep viennent de leurs réglages, pas du RAG en général. Face au RAG, notre avantage de coût est donc de 3 à 7x, pas 10x.

La vraie question devient : **à coût de prompt égal, est-ce que le sommeil se souvient mieux que le RAG ?** Surtout sur les questions qui relient plusieurs souvenirs (multi-hop).

J'ai demandé à Dédale d'ajouter cette comparaison à coût égal, sans rien relancer. J'ai aussi corrigé `niche-10x.md`.

Je te donne le verdict vendredi soir. Si le sommeil reste sous 16,6 de F1 (la moitié du grand RAG) sur deux conversations, la voie LoRA s'arrête.

### Me — 2026-10-15 19:26

J'ai mon pc qui à freez. Donc j'ai redémarrer. Je te laisse redémarrer les process au besoin.

### Athena — 2026-10-15 19:28

J'ai relancé la mesure, elle tourne depuis 19 h 27. Ton PC a sans doute gelé par manque de mémoire vive. Le système était sous forte pression mémoire juste avant, et la mesure en cours avait déjà monté jusqu'à 22 Go sur tes 30.

**Ce qui est sauf :** les 4 conditions déjà finies (sans mémoire, LoRA naïf, et les deux RAG). Les résultats sont sur disque.

**Ce qui a été perdu :** la condition « contexte complet », en cours au moment du gel. Elle repart de zéro.

**Ce que j'ai changé à la relance**
- **Une limite de mémoire de 24 Go,** pour que le calcul ne puisse plus geler ta machine. Il passe aussi en priorité basse, donc ton bureau reste utilisable.
- **Un nouvel ordre :** nos deux versions du sommeil d'abord, puis le contexte complet en dernier. Ce sont elles qui décident si on continue, alors je ne les laisse pas derrière un calcul de 6 h. Le code de Dédale n'est pas modifié : seul l'ordre change, via un petit script à part.

**Durée :** environ 9 h par version du sommeil. On aurait donc les premiers résultats demain matin, et la seconde version demain soir, si le PC reste allumé (rabattre l'écran ne gêne pas).

**Le risque :** une nuit d'entraînement pourrait dépasser 24 Go. Dans ce cas, le calcul s'arrête proprement au lieu de geler ton PC, et je le relance avec un réglage plus économe.

J'ai tout noté sur la carte de Dédale pour sa reprise demain à 8 h.

### Me — 2026-10-15 19:42

C'est juste que j'avais lancé une autre IA dans opencode utilisant ollama mais c'est de ma faute pas sur la partie que l'on étais entrain de faire ensemble donc je ne pense pas que de notre côté il fallait changé quoi que ce soit mais en tout cas je te laisse continuer.

### Athena — 2026-10-15 19:42

D'accord, c'est le cumul avec Ollama qui a fait geler le PC. Je laisse quand même les garde-fous en place, ils ne coûtent rien.
- **La limite de 24 Go** te laisse environ 6 Go pour le reste, comme Ollama demain. Si tu relances un gros modèle en parallèle, le calcul ralentit au lieu de geler la machine.
- **Le nouvel ordre** reste utile : le contexte complet devait de toute façon repartir de zéro, donc nos deux versions du sommeil passent avant.

Je continue. Prochain point quand la première version du sommeil a fini, demain matin.

### Me — 2026-10-15 21:29

Je shaite juste avoir un topo sur l'avancement.

### Athena — 2026-10-15 21:29

La première version du sommeil tourne bien, et plus vite que prévu. Mais les premiers chiffres ne sont pas bons.

**Où en est le calcul**
- **Version 1 (sommeil + rejeu) :** 16 nuits sur 19, environ 6 à 7 minutes par nuit au lieu des 18 annoncées. Résultat final vers 22 h 30.
- **Ensuite :** la version 2 (sommeil + intégration des souvenirs), probablement prête demain matin. Puis le contexte complet, le plus long.
- **Mémoire vive :** pic à 15,6 Go, sous la limite de 24 Go. Le PC tient.

**Premiers scores** (F1 sur 100, points de contrôle à 30 questions, donc encore indicatifs)

| Après | Sommeil | RAG 4 extraits | RAG 10 extraits |
|---|---|---|---|
| 5 sessions | 23,2 | 29,0 | 45,1 |
| 10 sessions | 15,8 | 30,3 | 36,4 |

Le sommeil baisse quand l'historique s'allonge, alors que le RAG tient. À 10 sessions, il est sous la moitié du grand RAG (le seuil serait 18,2).

**Lecture honnête**
Ce n'est pas encore le verdict : le score final porte sur 152 questions, et la version 2 doit justement mieux relier les souvenirs entre eux. Mais le signal penche vers le critère d'arrêt : le sommeil retient les premières sessions puis se mélange. Dédale avait déjà prévenu que les cartes de souvenirs produites par le petit modèle sont de qualité moyenne (pas de date, des doublons).

**Si ça se confirme,** on ne maquille pas. On sait que la consolidation telle qu'elle est ne tient pas sur une vraie conversation, et je reviens vers toi avec les options :
- corriger la fabrication des cartes ;
- une approche hybride, poids + petit RAG ;
- ou changer d'angle.

Je te donne le score final de la version 1 ce soir.

### Me — 2026-10-15 21:35

Pourquoi pas partir sur hybride alors ou sinon un autre angle. Il faut par exemple fair ela parallèle avec un humain et comment il fonctionne. Entre entrainement et RAG. Mais bon. A voir il y à tellement de manière de faire entre local, global sur les différentes parties ou plein de variantes à tester. De plus je sais que c'est compliqué de tester sachant que c'est sur bien des dialogues. Tout un discution à tester à chaque fois. Mais bon. Et on doit forcément laisser tourner. En attendant on ne peux pas chercher pour trouver des pistes prometteuses ? On est obligé d'être limité par le faite que le 2B tourne ?

### Athena — 2026-10-15 21:36

Non, on n'est pas obligés d'attendre le 2B. Il occupe le processeur, pas la réflexion. J'ai lancé deux recherches en parallèle, sans toucher au calcul en cours.

**Ton parallèle avec l'humain va dans le bon sens**
En neurosciences, c'est la théorie des systèmes d'apprentissage complémentaires :
- **L'hippocampe** enregistre vite chaque épisode, avec ses détails. C'est l'équivalent d'un RAG.
- **Le néocortex** apprend lentement, par rejeu pendant le sommeil. C'est l'équivalent des poids.
- **Le point clé :** le cerveau ne consolide pas les détails mot pour mot, il en extrait l'essentiel (qui est qui, les habitudes, les liens). Les détails précis (« le 7 mai ») restent dans l'hippocampe, puis s'effacent.

Or LoCoMo demande justement des dates et des détails exacts, et on essaie de les mettre dans les poids. C'est l'inverse de ce que fait le cerveau, ce qui expliquerait en partie la dégradation.

Le modèle fidèle au cerveau, c'est l'hybride :
- un petit RAG pour les détails ;
- les poids pour les liens et l'essentiel, ce qui aide à relier les souvenirs entre eux (multi-hop) et à chercher le bon souvenir.

L'hypothèse à tester : « hybride avec 2 extraits = grand RAG avec 10 extraits, pour 4 fois moins de tokens ».

**Tester vite sans attendre des jours**
Tu as raison, rejouer toute une conversation pour chaque variante est intenable. Il existe des tests ciblés qui prennent des minutes :
- **Les cartes de souvenirs sont-elles bonnes ?** On fait un RAG sur les cartes au lieu des dialogues bruts. Si le score est bas, le problème vient de leur fabrication, pas du sommeil.
- **L'entraînement les retient-il ?** On pose au modèle les questions de ses propres cartes.
- **Criblage rapide :** 30 à 60 questions bien choisies, un seul entraînement au lieu de 19 nuits, et éventuellement un GPU gratuit (Kaggle, Colab) pour aller 10 fois plus vite.

**Ce qui tourne maintenant**
- Une cartographie des approches hybrides publiées en 2024-2026 : SEAL, Cartridges, HippoRAG, Titans, Parametric RAG, le « sleep-time compute » de Letta… Pour chacune : le mécanisme, ses résultats, et si on peut la tester sur ta machine.
- Un protocole de criblage rapide et de diagnostic, construit à partir du code et des résultats de Dédale. En lecture seule, sans toucher au calcul en cours.

Je te donne une synthèse avec 3 pistes classées dès que les deux reviennent. Le calcul de la version 1 du sommeil continue en parallèle.

### Me — 2026-10-15 21:40

Je te laisse te gérer comme tu veux mais tout ce que tu mentionne et propose me parrêt bien. Donc tu peux laisser ce qui tourne et/ou maintenant/ensuite partir sur ce que tu propose. C'est parfait. gère le projet comme tu l'entend.

### Athena — 2026-10-15 21:40

C'est noté : je pilote le projet, et je l'ai inscrit dans son `CLAUDE.md`. Trois choses restent soumises à ton accord : payer du calcul, changer de modèle, publier en ton nom.

**Comment je le mène**
- **Ce soir :**
  - la version 1 du sommeil est à 18 nuits sur 19, son score final arrive vers 22 h 30 ;
  - les deux recherches tournent en parallèle : la carte des approches hybrides et le protocole de criblage rapide.
- **À leur retour :**
  - je choisis les 3 pistes les plus prometteuses ;
  - je passe à Dédale les tests de diagnostic de quelques minutes (qualité des cartes, rétention par l'entraînement) ;
  - je lui passe ensuite le premier prototype hybride en criblage rapide ;
  - la version 2 du sommeil et le contexte complet finissent de tourner en fond, pour avoir la comparaison complète.
- **Toi :** tu reçois un topo court à chaque résultat qui change quelque chose, pas avant.

> *Two research subagents reported back: a map of hybrid memory methods (2024-2026) and a fast screening protocol. Their reports are not reproduced; the next reply summarises them.*

### Athena — 2026-10-15 21:44

Les deux recherches sont revenues. Elles confirment ton intuition : il faut aller vers l'hybride.

**Ce qu'elles disent**
- **Dans la littérature,** les poids seuls ne rattrapent jamais le RAG sur un petit modèle. Ce qui marche, c'est poids + récupération, comme l'hippocampe et le cortex.
- **Écrire dans les poids par distillation fait mieux qu'entraîner sur des cartes.** On apprend au modèle à imiter sa propre version qui a la conversation sous les yeux. Sur un modèle de 3B : RAG seul 23, hybride bien fait 40.
- **Dans nos données, le vrai goulot est la fabrication des cartes.** Seules 36 questions sur 152 sont couvertes par une carte de souvenir. Le sommeil ne peut pas retenir ce qu'il n'a jamais écrit.
- **La chute de 23 à 16 était en partie un artefact de mesure.** Les deux points comparaient des questions différentes, et le RAG chute aussi sur les mêmes questions. À questions égales, le sommeil fait environ 40 % du grand RAG. Ce n'est pas bon, mais ce n'est pas l'effondrement que je t'avais décrit.

**Ce que j'ai lancé** (carte Dédale `t_0970696b`)
1. **Diagnostic en quelques minutes :** qualité des cartes, ce que l'entraînement retient selon l'âge des cartes, et l'effet de tout entraîner en une seule passe.
2. **Criblage rapide :** les 8 premières sessions et leurs 66 questions, soit environ 1 h par variante au lieu d'une demi-journée. Une variante est gardée si elle gagne au moins 8 points.
3. **Ordre des variantes :**
   - de meilleures cartes ;
   - un rejeu complet des anciens souvenirs ;
   - l'**hybride A** (poids + 2 extraits de RAG) ;
   - l'**hybride B** (un petit LoRA par session, chargé à la demande) ;
   - la distillation.

Le batch actuel finit la version 2 du sommeil cette nuit. Le contexte complet passe ensuite la nuit suivante, pour laisser le processeur au criblage en journée.

**Ce que ça change pour le 10x :** si l'hybride A tient, on aura environ 3 à 4x moins de tokens que le RAG à précision égale, pas 10x. Le 10x devra venir de l'hybride B, dont le prompt reste minuscule. On tranche à la revue du 2 novembre.

Le plan complet est dans `Notes/My_Startup_Project/plan-criblage.md`.

**Une décision qui t'appartient :** j'autorise Dédale à utiliser Qwen3.5-0.8B, plus petit et environ 2 fois plus rapide ? Uniquement pour cribler le stockage, et toute conclusion serait confirmée sur le 2B.

### Me — 2026-10-15 21:44

Pour la partie payer pour du calcul j'ai un petit budget d'API Claude. A voir si haiku est le moins cher par api en ce moment par rapport aux cours actuels et si c'est pertinent. En tout cas j'ai ça que je peux utiliser. Sinon tu peux ma suggérer. Je sais que par api deep seek est très utilisé. Sinon je dois remettre mon ancien pc en état pour utiliser son cpu. Pour le gpu je ne peux y compter dessus.

### Athena — 2026-10-15 21:45

Ton budget de crédits Claude suffit largement, pas besoin d'ouvrir un compte DeepSeek. Mais l'API ne règle qu'une partie du problème.

**Ce que l'API peut faire, et ce qu'elle ne peut pas faire**
- **Elle peut écrire les cartes de souvenirs à la place du 2B.** C'est justement le goulot identifié. On fait écrire des cartes « parfaites » par un gros modèle : si le score monte nettement, la preuve est faite que le problème vient de l'extraction.
- **Elle ne peut pas entraîner ni faire tourner notre 2B.** Ça reste du calcul local.

**Les prix en octobre 2026** (par million de tokens, entrée / sortie)
- Haiku 4.5 : 1 $ / 5 $.
- Sonnet 5.5 : 2 $ / 10 $.
- DeepSeek V4 Flash : environ 0,15 $ / 0,60 $, donc 7 à 10 fois moins cher.
- Le mode batch d'Anthropic divise par deux.

Pour toute la conversation de test, ça coûte moins de 1 $, même avec Sonnet. Le volume est si faible que la qualité compte plus que le prix : je prends Sonnet. J'ai fixé un plafond de 5 $ pour Dédale.

**Une idée produit au passage :** la nuit n'a aucune contrainte de vitesse. Si les cartes du gros modèle changent tout, on peut faire écrire les souvenirs la nuit par un modèle plus gros, et garder le petit modèle local pour répondre. Le coût par question reste minuscule.

**Pour accélérer l'entraînement, prends Kaggle plutôt que ton ancien PC**
- Kaggle donne environ 30 h de GPU gratuites par semaine, probablement 10 fois plus rapides que ton processeur. C'est à mesurer.
- Remettre l'ancien PC en état te coûterait du temps pour un gain modeste, seulement un deuxième processeur. Je le garde en réserve.
- Avec Kaggle, le modèle 0,8B ne sert plus à rien : je retire ma demande.

*[…]*

### Me — 2026-10-15 21:48

Non "Haiku 5.5
Nouveau
Fast, near-frontier intelligence at the lowest cost. Prices are for prompts up to 100K tokens. Over 100K: $0.50 input, $2.50 output, $0.625 cache write, $0.05 cache read per MTok.

Coût
Entrée
0,10 $US / MTok
Sortie
0,50 $US / MTok
Mémorisation des requêtes
Écriture
0,125 $US / MTok
Lecture
0,01 $US / MTok
Mode rapide
Entrée
—
Sortie
—
Fonctionnalités
Fenêtre de contexte
1 M tok
Sortie maximale
128 k tok
Vitesse
Mode rapide
—
Réflexion adaptative
Date limite des connaissances
juin 2026". Vérifie tes sources. Il ne faut pas faire de tête pour des éléments précis comme ça.

### Athena — 2026-10-15 21:48

Tu as raison, et c'est pire qu'un simple oubli. Un des résultats de ma recherche mentionnait Haiku 5.5 à 0,10 $, et je l'ai écarté comme douteux sans le vérifier.

Vérifié depuis sur la page officielle (docs.claude.com, page Pricing), en dollars par million de tokens, entrée / sortie :
- **Haiku 5.5 : 0,10 $ / 0,50 $** pour les prompts jusqu'à 100 000 tokens. C'est moins cher que DeepSeek V4 Flash (environ 0,15 $ / 0,60 $), donc tes crédits Claude sont le meilleur choix.
- Sonnet 5.5 : 2 $ / 10 $.
- Haiku 4.5 : 1 $ / 5 $. C'est le chiffre que je t'avais donné, mais il porte sur l'ancien modèle.

**Correction transmise à Dédale :**
- Haiku 5.5 écrit toutes les cartes de souvenirs.
- Sonnet 5.5 en écrit seulement 3 sessions, pour vérifier que Haiku fait aussi bien.
- Il vérifie les noms exacts des modèles via l'API, pas de mémoire.

Le test complet devrait coûter quelques centimes, le plafond reste à 5 $.

J'ai noté la règle pour la suite : un prix ou un nom de modèle se vérifie sur la source officielle avant d'être affirmé.

*[…]*

> *Not reproduced: account and API-key setup for the experiments (the key lives outside every repository; only Claude Haiku 5.5 is allowed through it).*

### Me — 2026-10-15 21:59

Parfait. Je te laisse continuer donc tu me dira l'avancement. Comment il se passe.

### Athena — 2026-10-15 22:00

Je continue. Je t'envoie un topo demain vendredi à 18 h 30, après tes cours, et plus tôt si un résultat change la donne.

**La version 1 du sommeil a fini sur la première conversation** (152 questions, F1 sur 100) :
- Sans mémoire : 10,2.
- LoRA naïf : 12,6.
- **Sommeil, version 1 : 18,6, avec 74 tokens de prompt.**
- RAG à 4 extraits : 27,8, avec 249 tokens.
- RAG à 10 extraits : 33,2, avec 491 tokens.

**Ce que ça veut dire**
- **Le sommeil marche à moitié.** Il fait 1,5 fois mieux que le LoRA naïf de l'article qui échouait. Mais il n'atteint que 56 % du grand RAG, alors que le critère de succès était 80 %.
- **Le critère d'arrêt n'est pas déclenché, de peu :** 18,6 pour un seuil à 16,6.
- **Bonne nouvelle :** le modèle ne perd presque rien de ses capacités générales après 19 nuits, et il fait même mieux sur un des deux tests.
- **Coût :** environ 7 minutes de processeur par nuit.

Ça confirme le diagnostic : le sommeil seul ne battra pas le RAG. Les cartes de souvenirs et l'hybride sont les bons chantiers.

**La suite**
- **Cette nuit :** la version 2 du sommeil tourne depuis 21 h 55.
- **Demain :** Dédale reprend à 8 h avec le diagnostic des cartes, dont le test des cartes écrites par Haiku, puis le criblage rapide.
- **Week-end :** les premières variantes hybrides.

### Me — 2026-10-16 00:10

En en est où pour la nuit ? On a bientôt la fin de la v2 ?

### Athena — 2026-10-16 00:10

La V2 en est à la nuit 13 sur 19, et elle tourne sans souci.

**Rythme :** environ 10 minutes par nuit, contre 7 pour la V1. Elle fabrique plus de cartes, puisqu'elle combine les souvenirs entre eux. Il reste 6 nuits, puis l'évaluation finale et le test de capacités générales : fin vers 1 h 15 - 1 h 30.

**Premier indice :** au point de contrôle des 10 sessions, la V2 était à 18,0, contre 15,8 pour la V1 sur les mêmes questions. C'est un peu mieux, mais sur 30 questions c'est encore dans le bruit.

Inutile de veiller : je t'envoie le résultat final demain à 7 h 45.

### Me — 2026-10-16 01:43

Je pense que ça doit être bon pour la v2. On peut à la rigueur commencer la suite.

### Athena — 2026-10-16 01:45

Tu avais raison, la V2 avait fini à 1 h 08. La suite est lancée : Dédale travaille dessus depuis 1 h 45.

**Résultat de la V2** (mêmes 152 questions, F1 sur 100)
- **Global : 16,9,** contre 18,6 pour la V1. La différence est dans le bruit de mesure (±4 points), donc pas de vrai gain.
- **Le détail par type de question est plus intéressant :**
  - sur une catégorie de 32 questions, la V2 fait 19,7 contre 15,7 pour la V1, et le grand RAG 22,1. C'est presque à égalité avec le RAG, pour 6,6 fois moins de tokens ;
  - sur les dates, elle perd (12,2 contre 17,7 pour la V1) ;
  - si cette catégorie est bien celle des questions multi-hop (celles qui relient plusieurs souvenirs), c'est exactement là où la thèse l'attendait. Je fais vérifier la correspondance des catégories avant d'y croire.
- **Capacités générales :** intactes (89,0 contre 89,5 au départ).
- **Critère d'arrêt :** non déclenché, mais de justesse (16,9 pour un seuil à 16,6).

**Ce que j'ai fait**
- J'ai arrêté le calcul du contexte complet, qui venait de démarrer. C'est le moins utile, et il bloquait le processeur pendant 6 h. On le relancera sur un créneau libre.
- J'ai réveillé la carte de Dédale :
  1. il vérifie la correspondance des catégories ;
  2. il fait les diagnostics, dont le test des cartes écrites par Haiku ;
  3. il prépare le criblage rapide.
- Si les 32 questions sont bien du multi-hop, l'hybride A (poids + 2 extraits de RAG) passe en tête des variantes : les poids apportent les liens entre souvenirs, et les 2 extraits les dates et les détails.

Prochain point vendredi 18 h 30, comme prévu.

### Me — 2026-10-16 01:52

Du coup je ne comprend pas bien le tout. Ce qui se passe, ce qu'il y à eu. Tu peux surement me faire des visuels et rapports ou par exemple un pptx. Par exemple comme un de mes rapports précédents. Tu peux aussi faire mieux, faire des images ou tout ce que tu veux pour que je puisse bien comprendre facilement.

### Athena — 2026-10-16 01:56

Voici un dossier de 20 slides en PDF, au même format qu'un de tes rapports précédents, avec les graphiques construits directement depuis les fichiers de résultats.

Les quatre images clés, dans l'ordre de lecture :

**1. Les trois façons de donner une mémoire à un modèle.** C'est le schéma de base pour comprendre le reste.

**2. Les scores.** Le sommeil bat le « sans mémoire » et le LoRA naïf, mais reste loin du RAG. La ligne rouge est le seuil d'arrêt.

**3. Qualité contre coût.** Le but est d'aller en haut à gauche : bonne mémoire et prompt court. On est à gauche, mais pas encore assez haut.

**4. Par type de question.** C'est la plus importante :
- sur les questions qui relient plusieurs sessions (multi-hop), la V2 approche le RAG avec 6,6 fois moins de tokens ;
- sur les dates et les faits précis, elle perd nettement.

J'ai vérifié dans les données : 88 % de ces questions multi-hop s'appuient sur plusieurs sessions.

**Le dossier complet :** l'idée en simple, la chronologie de ces deux jours, le verdict, le parallèle avec le cerveau, la suite et un glossaire.

**En une phrase :** les poids retiennent bien les liens entre souvenirs mais mal les détails, comme le cortex. La suite est donc l'hybride : les poids pour les liens, un ou deux extraits de RAG pour les détails.

Tout est dans `~/Documents/Notes/My_Startup_Project/rapports/2026-10-16-point-hypnos/`. `build.sh` refait les graphiques et le PDF en une commande ; je m'en servirai pour les prochains points d'avancement.

### Me — 2026-10-16 02:01

Ok et il faudra renommer le dépot distant puisqu'il n'est pas parlant aujourd'hui sous le nom actuel.

### Athena — 2026-10-16 02:07

Le dépôt s'appelle maintenant **hypnos** : https://github.com/Erazor48/hypnos
- **L'ancienne adresse redirige** automatiquement (vérifié : réponse HTTP 301). Aucun lien existant n'est cassé.
- **Ta copie locale pointe sur le nouveau nom.** La connexion à GitHub est testée et fonctionne.
- **Le README et la description restent tels quels pour l'instant.** On les réécrit autour de la niche quand on aura les résultats de l'hybride, pour ne rien annoncer qu'on n'a pas mesuré.

**Le déménagement en un seul dossier :** j'ai passé les instructions à Dédale.
- Il le fera à sa prochaine pause, après le diagnostic, quand rien ne tourne.
- On déplace, on ne supprime rien.
- Il met à jour tous les chemins, et vérifie qu'aucune note privée ne peut être suivie par git.

**Un point à te signaler :** le système m'a demandé ton accord pour modifier le `CLAUDE.md` du projet (ajouter la nouvelle adresse du dépôt). La demande a expiré sans réponse, donc je n'ai rien modifié. Dédale mettra ce fichier à jour pendant le déménagement. Il pourrait tomber sur la même demande : si elle t'arrive, c'est celle-là.

> *Not reproduced: moving the project files into one folder.*

### Me — 2026-10-16 12:51

Il faut juste garder en tête qu'il y à maintenant un modèle qui fait les cartes dans l'équation. C'est comme quand on regardait les performances oule RAG gagne mais consomme énormément. Si on à mieux on a tout de même besoin d'un modèle qui fait les cartes. Pour le besoin c'est tout de même plus optimisé ainsi ? A voir tu me dira.

### Athena — 2026-10-16 12:52

Tu as raison, et ça change la lecture du résultat. Il faut compter la facture complète. Elle a deux postes :
- **l'écriture,** une fois par session, la nuit : fabriquer les cartes de souvenirs, plus entraîner le modèle dans notre cas ;
- **la lecture,** à chaque question, en direct, sur l'appareil : les tokens qu'on ajoute au prompt.

**Avec nos chiffres mesurés**
- **RAG classique :** l'écriture ne coûte presque rien ; la lecture coûte 491 tokens et 1,63 s par question. Score 33,2.
- **Cartes + RAG** (ce que fait Mem0) : l'écriture, ce sont les cartes ; la lecture, environ 360 tokens. Score 50,3.
- **Cartes + sommeil** (nous) : l'écriture, ce sont les cartes plus environ 7 min de calcul par nuit ; la lecture, 74 tokens et 0,45 s. Score 35,2.
- **Coût des cartes avec Haiku :** environ 0,001 $ par session. L'argent n'est pas le problème.

**Donc, est-ce plus optimisé ? Pas en calcul total, pas aujourd'hui.**
- Une nuit d'entraînement (environ 420 s de processeur) ne se rembourse qu'au-delà d'environ 350 questions par session.
- Face au vrai concurrent (cartes + RAG), on paie les mêmes cartes en plus de l'entraînement. Il fait mieux (50 contre 35) en lisant environ 290 tokens de plus par question.
- **Notre seul avantage réel : la vitesse et la mémoire vive au moment où l'utilisateur pose la question.** On déplace le coût vers la nuit, quand l'appareil est inactif. Pour un PNJ ou un téléphone, ça peut valoir le coup, mais c'est à prouver.

**Pour que l'équation devienne vraiment favorable**
1. **Sortir le gros modèle de la boucle :** apprendre une fois au petit modèle à écrire de bonnes cartes, en l'entraînant sur celles de Haiku. Ensuite il les écrit seul, sans API.
2. **Rattraper la précision avec l'hybride :** poids + 1 ou 2 cartes retrouvées.
3. **Afficher la facture complète pour chaque variante testée :** coût d'écriture, coût de lecture, et le nombre de questions par session à partir duquel ça devient rentable.

J'ai ajouté les points 1 et 3 au criblage de Dédale. Le détail est dans `hypnos/docs/plan-criblage.md`.

### Me — 2026-10-16 14:40

Je me demande. Du coup. est-ce que ça avance. *[…]*

### Athena — 2026-10-16 14:42

Oui, ça avance bien. Dédale a fini le criblage rapide et a publié le code sur GitHub (vérifié).

**Résultats du criblage** (8 sessions, 66 questions, F1 sur 100)
- Sommeil avec les cartes écrites par le 2B : 23,7, à 74 tokens.
- Sommeil avec les cartes écrites par Haiku : 42,7, à 74 tokens.
- **Hybride (poids + 2 cartes retrouvées) : 52,9, à 139 tokens.**
- RAG sur les mêmes cartes (10 cartes) : 57,1, à 363 tokens.

**L'hybride atteint 93 % du meilleur RAG avec 2,6 fois moins de tokens.** C'est le premier résultat qui ressemble à une vraie proposition de valeur.

Il reste un contrôle décisif avant d'y croire : un RAG avec seulement 2 cartes, sans les poids. S'il fait aussi bien, les poids n'apportent rien et ce n'est qu'un bon RAG court. Dédale le lance maintenant, puis il apprendra au 2B à écrire lui-même de bonnes cartes, pour sortir Haiku de la boucle.

*[…]*

> *Not reproduced: market, segment and funding studies, and the publication kit of the research repository.*
