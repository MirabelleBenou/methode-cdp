# GLOSSAIRE — les mots de la méthode CdP
### 26 novembre 2026 · un terme, une ou deux lignes, le document où il vit

*Les chemins sont ceux du package. Pour démarrer, tu n'as besoin que des termes de la première partie : le noyau
([`NOYAU.md`](NOYAU.md)) les emploie tous ; les autres parties servent quand tu ajoutes une extension (table de `NOYAU.md` §6).*

---

## 1 · Les personnes et les sessions

| terme | ce que c'est | où il vit |
|---|---|---|
| **porteur** | toi : celui qui décide et valide à l'écran, et donne le go d'une release (l'action du dépôt la publie). Il ne parle qu'au CdP (ou à la coordination). | `NOYAU.md` §1 ; [`skill/SKILL.md`](skill/SKILL.md) §2 |
| **CdP** (chef de projet) | la session longue d'Opus qui décide avec toi, mesure, écrit les cadrages, lance le dev, réceptionne, clôt et tient les vivants. Il n'écrit pas le code livré. | `NOYAU.md` §1 ; [`modeles/METHODE.md`](modeles/METHODE.md) §1 |
| **dev** | la session (modèle et effort par défaut : la méthode §6) qui exécute un cadrage, un lot à la fois. Il ne parle qu'au CdP : par ce qu'il pousse et par sa réponse finale. | [`modeles/PROMPT_DEV.md`](modeles/PROMPT_DEV.md) ; `skill/SKILL.md` §6 |
| **sous-agent** | une session que le CdP lance depuis la sienne (outil Agent), sans son contexte, avec une commande en quatre parts. Le dev en est un ; une lecture déléguée aussi. | [`modeles/COMMANDE_DEV.md`](modeles/COMMANDE_DEV.md) §A ; [`DEPENDANCES_CLAUDE.md`](DEPENDANCES_CLAUDE.md) |
| **dev externe** | un exécutant qui n'est pas un sous-agent Claude (un autre outil d'IA, une personne), déclenché par toi : il ne parle au CdP que par ce qu'il pousse, construit une partie d'un lot à deux parties (ses fichiers en `_EXT`) et se réceptionne à froid. Une extension. | `modeles/METHODE.md` §2 (étape 2) ; [`modeles/PROMPT_DEV_EXTERNE.md`](modeles/PROMPT_DEV_EXTERNE.md) |
| **CdP temporaire** | un second CdP sur un même produit (`-2`), pour vider une longue file : des groupes entiers, aucun chantier nouveau ; il se ferme quand sa file est vide. | `modeles/METHODE.md` §1 bis |
| **coordination** (le coordinateur) | la session qui tient la méthode, la table des domaines, le lancement des CdP, le package, l'outillage des vivants, l'arbitre et le contrôleur. Elle ne cadre aucun lot de produit. | [`LISEZ_MOI.md`](LISEZ_MOI.md) §2 bis ; `modeles/METHODE.md` §1 bis |
| **domaine** | un CdP, son périmètre, son checkpoint et son témoin. Une ligne de la table des domaines. | `modeles/METHODE.md` §1 bis ; `modeles/domaines.yaml` |

## 2 · Le lot, du cadrage à la clôture

| terme | ce que c'est | où il vit |
|---|---|---|
| **lot** | l'unité de travail d'un dev : un cadrage, une branche `lot/v<X.Y>` (ou `lot/<nom du lot>` pour un livrable publié par release), un commit de livraison, un rapport. | [`3_GITHUB.md`](3_GITHUB.md) §3 ; `modeles/METHODE.md` §2 |
| **cadrage** | le document autoportant d'un lot : ce qu'il fait, ce qui ne bouge pas, la liste exacte des fichiers permis, des critères en deltas contre la base, les arrêts. Le dev part de lui. | [`modeles/CADRAGE.md`](modeles/CADRAGE.md) ; `modeles/METHODE.md` §3 |
| **pré-cadrage** | les règles, critères et textes d'un lot qui n'a pas encore pris son livrable, sans version ni attendus ; il devient le cadrage quand le lot le prend. | `modeles/METHODE.md` §1 bis |
| **addendum** | `ADDENDUM_<n>.md`, écrit par le CdP pour lever un arrêt ou corriger un écart, tant que rien n'a été remis ni déployé. | [`modeles/LOT_FICHIERS.md`](modeles/LOT_FICHIERS.md) §A |
| **arrêt** | `ARRET_<n>.md`, écrit par le dev quand un point est ambigu, impossible ou contraire à l'état réel : il s'arrête au lieu de trancher. Un arrêt juste n'est jamais un reproche. | `modeles/LOT_FICHIERS.md` §B |
| **concept validé** | pour un écran, un module ou une fonction neufs : ce que l'utilisateur y fait, ce qu'il y voit, ce qui est hors du lot — validé par le porteur avant le lancement ; le détail créatif reste au CdP. | `modeles/METHODE.md` §3 ; `NOYAU.md` §3 |
| **maquette** | le rendu d'un écran avant qu'on le construise : soit celle du CdP, faite par le vrai code ; soit demandée au dev, qui la livre par un arrêt (`MAQUETTE_<n>.md`). | `modeles/METHODE.md` §2 et §3 bis |
| **charte d'interface** (vivante) | `<Dossier>/Design/CHARTE_UI.md` : la charte validée, la table des fonctions communes et le lexique ; un lot d'écran cite les lignes qu'il touche, la réception les vérifie, un lot qui en change une la met à jour. | `modeles/METHODE.md` §3 |
| **banc** | l'outillage qui mesure une archive (fichiers, tests, lint, empreintes) ; il se construit par le premier lot, un lot d'outillage. | `NOYAU.md` §3 ; `LISEZ_MOI.md` §5 |
| **portes** | les mesures du banc que le dev passe sur sa livraison (P0 à Pn). | `modeles/PROMPT_DEV.md` §4 (et les portes d'un lot de complexité faible) |
| **attendus** | les résultats attendus de la réception, calculés au cadrage par le CdP, jamais dans un dépôt que le dev doit lire ; il ne les lit pas (une règle de son prompt, pas un mur). | `modeles/METHODE.md` §2 |
| **réception à froid** | le CdP remesure indépendamment, sur `git archive` du commit livré : critères en deltas, diff lu contre les règles, rendus regardés. Ce que le rapport du dev dit ne se recopie jamais. | `modeles/METHODE.md` §4 |
| **relecture indépendante** | pour un lot moyen ou fort, ou qui ajoute une dépendance : un sous-agent neuf, d'un autre modèle que le dev, lit le diff et rend des constats ; le CdP les tranche à la réception. | `modeles/METHODE.md` §4 |
| **clôture** | ce que fait le CdP une fois par lot reçu : fusion en avance rapide après ta validation, registre, chantiers, commit « Lot clos », ⟨avec l'extension du miroir : miroir au projet⟩, checkpoint. | `modeles/METHODE.md` §6 |
| **train de lots** | trois lots au plus d'un même livrable, chacun d'un sujet, que le porteur valide d'une seule décision ; le lot en cours est `en-vol`, ceux qui attendent la validation sont `livre`. | [`modeles/METHODE.md`](modeles/METHODE.md) §2 bis |
| **lot rapide** | un texte, une règle, un mot à changer : moins de 100 lignes hors tests, sans écran neuf ; son cadrage dit sur une ligne ce qu'il joue de la suite. | [`modeles/METHODE.md`](modeles/METHODE.md) §2 bis |
| **suite entière** | tous les tests du dépôt ; une fois par train et avant chaque release, ou le passage de la CI sur le commit livré là où elle tourne. | [`modeles/METHODE.md`](modeles/METHODE.md) §2 ter |
| **lot de banc** | un lot qui accélère la suite sans changer le produit (attentes sur une condition, tests en parallèle, CI). | [`modeles/METHODE.md`](modeles/METHODE.md) §2 ter |
| **livrable** | ce qui se remet ou se déploie ; dans les chantiers, le dépôt de code d'où sort la release. Un seul lot en vol par livrable. | `modeles/METHODE.md` §1 bis |
| **ressource partagée** | une machine ou un logiciel qu'un seul lot à la fois peut occuper (ta machine et son jeu) ; elle se prend comme un livrable (`ressource:`). | `modeles/METHODE.md` §1 bis |
| **version** (les deux régimes) | *déployé à chaque lot* (application en production, agent, déployeur) : la version se calcule quand le lot prend le livrable, par la règle de la méthode §2, étape 6 (jamais `main` plus un). *Publié par release* (outil téléchargé en paquet) : le lot ne porte pas de version de release, sa branche est `lot/<nom du lot>`, il complète la section « Unreleased » du CHANGELOG ; la release se fait à ta demande, publiée par l'action du dépôt. Une livraison = un nouveau numéro. | `modeles/METHODE.md` §2 (étape 6), §6 ; [`modeles/depot-app/CHANGELOG.md`](modeles/depot-app/CHANGELOG.md) |
| **numéro de dev** | `<PRÉFIXE>-V<x.y.z>+<n>` : ce qui tourne sur un serveur sans être publié, le n-ième lot depuis la release `x.y.z` ; `n` repart à 1 à chaque release. Le contrôle 4 le lit `(x, y, z, n)`. | `modeles/METHODE.md` §2 (étape 6) ; `modeles/verifier_vivants.py` |

## 3 · Les vivants

| terme | ce que c'est | où il vit |
|---|---|---|
| **vivants** (documents vivants) | ce qui bouge avec le projet : méthode du projet, checkpoint, registre, plan, `chantiers.yaml`. Au dépôt des vivants ⟨, avec l'extension du miroir : et en miroir au projet claude.ai⟩ ; le CdP les écrit seul, à chaque lot clos. | `LISEZ_MOI.md` §2 et §4 ; [`modeles/depot-vivants/README.md`](modeles/depot-vivants/README.md) |
| **checkpoint** | l'état réel du projet, sous un plafond (la méthode §6) : le point d'entrée de chaque session de CdP. Un par domaine. | [`modeles/CHECKPOINT.md`](modeles/CHECKPOINT.md) |
| **ligne fixe** (ligne de reprise) | le message prêt à coller dans une conversation neuve pour reprendre un domaine ; il nomme tous les dépôts du domaine. Elle est en tête du checkpoint et au README des vivants. | `modeles/CHECKPOINT.md` ; `modeles/depot-vivants/README.md` |
| **témoin** | la ligne « Session en activité : <identifiant court> » en tête d'un checkpoint : qui travaille sur le domaine. L'identifiant court est les huit derniers caractères de l'identifiant de session. Il se juge à son silence, qui n'est qu'une information, jamais un oubli signalé ; le silence de la coordination ne se juge pas. Le modèle de la session se constate à son commit : sa première réponse cite la ligne `Co-Authored-By`. | `modeles/METHODE.md` §6 (« Le témoin ») ; `skill/SKILL.md` §4 |
| **file** | la liste de ce qui reste à faire, dans la section `## §<n> · La file` d'un checkpoint ; elle ne porte que des chantiers inscrits, cités par leur id. | `modeles/METHODE.md` §6 ; `modeles/CHECKPOINT.md` |
| **passation** | le geste par lequel un CdP passe la main à une session neuve, sur l'accord du porteur, que le CdP recommande à la mesure du contexte ; les seuils sont à la méthode §6. Jamais avec un dev en vol. | `NOYAU.md` §4 ; `modeles/METHODE.md` §6 |
| **deux relevés** | la mesure du contexte : la skill `explain-usage` appelée deux fois de suite, chaque appel seul dans sa requête, chacun avec son argument fixé — sans graphique, le second écrit une ligne et la session reprend sa tâche ; le contexte est la différence des sommes `input` + `cacheWrite` + `cacheRead`. | `modeles/METHODE.md` §6 (« La passation ») |
| **compaction** | le résumé que le produit fait de lui-même d'une conversation longue : le compte de jetons baisse, mais la session perd ce qu'elle avait lu. Le CdP le dit en tête de réponse, mesure, relit depuis le dépôt et vérifie ce qu'il croit fait. | `modeles/METHODE.md` §6 (« La passation ») |
| **signe de saturation** | ce qui montre qu'un contexte est trop plein : pertes de fil, contradictions, une décision oubliée. Chaque passation note ceux qu'elle a vus (ou « aucun »). | `modeles/METHODE.md` §6 ; `modeles/CHECKPOINT.md` |
| **registre** (des arbitrages) | les décisions, numérotées R1, R2… ; une entrée tient sous son plafond (la méthode §6). | [`modeles/REGISTRE_ARBITRAGES.md`](modeles/REGISTRE_ARBITRAGES.md) |
| **numéro réservé** | un numéro de décision se prend en poussant seule la ligne « réservé » ; le push refusé, on prend le suivant. | `modeles/METHODE.md` §1 bis |
| **plan et journal** | la feuille de route, et le journal des versions : une ligne par lot clos, la seule source du fait d'un lot (dev, durée, arrêts, réception, empreinte, validation) ; ailleurs, on le cite. | [`modeles/PLAN.md`](modeles/PLAN.md) |
| **chantier** | une entrée de `chantiers.yaml` : un sujet à faire, en cours ou fini. Statuts : `a-venir`, `a-cadrer`, `en-vol` (un lot a pris le livrable), `livre` (un lot de train livré, qui attend la validation du train), `dette`, `recette`. | `modeles/chantiers.yaml` |
| **groupe** (de chantiers) | le champ `groupe:` qui réunit des chantiers à faire en un seul lot ; un CdP qui en cadre un prend le groupe entier, ou dit pourquoi il le coupe. | `modeles/METHODE.md` §6 ; `modeles/chantiers.yaml` |
| **dette** | un chantier retenu qui attend un déclencheur (« à grouper avec le prochain lot qui touche tel fichier ») ou ta présence (un accès à ta machine). | `modeles/chantiers.yaml` ; `modeles/METHODE.md` §3 |
| **recette** | le statut d'un chantier livré et validé ; le délai de la méthode §6 passé, il sort vers l'archive du mois. | `modeles/METHODE.md` §6 |
| **tableau publié** | la page `chantiers.html`, fixe et sans aucune donnée, et son fichier de données `chantiers.json` à côté, publiés ensemble au même lien, à la passation. | `modeles/METHODE.md` §6 ; `modeles/generer_tableau.py` |
| **fichier de données** | `chantiers.json`, que le générateur écrit à côté de la page ; la page le lit par `fetch`. | `modeles/generer_tableau.py` ; `modeles/depot-vivants/README.md` |
| **vérificateur** | `verifier_vivants.py` : le contrôle en lecture seule des vivants partagés (douze contrôles, dont le 6, la page et ses données contre leur régénération, et le 11, les `.yaml` en YAML valide). | `modeles/verifier_vivants.py` ; `modeles/depot-vivants/README.md` |
| **fiche produit** | le checkpoint d'un produit qui a plusieurs CdP de modules : le commun (rituel, banc, circuit, pièges), jamais l'état. | `modeles/METHODE.md` §1 bis |

## 4 · Les extensions, le pont et le repli

| terme | ce que c'est | où il vit |
|---|---|---|
| **noyau** | le document qui suffit à un porteur seul avec un CdP pour démarrer, et la table des extensions. | `NOYAU.md` |
| **extension** | ce que la méthode ajoute quand un signe vécu l'appelle : les extensions de `NOYAU.md` §6, chacune avec son signe. | `NOYAU.md` §6 |
| **arbitre** | une action GitHub quotidienne, sans session : elle contrôle les vivants partagés et les checkpoints, dépose un chantier par écart nouveau, archive, tient son journal, et n'échoue que s'il est en panne : ses constats vont aux CdP, et le contrôleur en fait le point au porteur chaque semaine. | `LISEZ_MOI.md` §2 ter ; [`modeles/ARBITRE.md`](modeles/ARBITRE.md) |
| **audit ponctuel** | un regard extérieur au CdP, à la demande, pour tous les modes : une session ou un sous-agent neuf, en lecture seule sur les dépôts, qui rend preuves, verdict, constats classés et recommandations. | `NOYAU.md` §6 ; [`modeles/AUDIT.md`](modeles/AUDIT.md) |
| **garde-fou** (de la session) | le contrôle que fait la session sur ses propres gestes : une écriture au dépôt d'ordres, une publication, un rattachement de dépôt ne passent que si le porteur les a demandés dans la conversation ; la ligne de go et la ligne fixe valent cette demande. | `modeles/METHODE.md` §4 bis ; [`DEPENDANCES_CLAUDE.md`](DEPENDANCES_CLAUDE.md) |
| **contrôleur** | une session Opus neuve, chaque lundi, par tâche planifiée : elle juge la forme des documents (contradiction, oubli, doublon, historique inutile) et rend des constats prouvés, sous le plafond de la méthode §6, en chantiers pour leur propriétaire. | `LISEZ_MOI.md` §2 ter ; [`modeles/CONTROLEUR.md`](modeles/CONTROLEUR.md) |
| **dépôt d'ordres** | un dépôt privé où le CdP pousse ses ordres et d'où l'exécutant serveur les tire ; il sert aussi de pont d'échange de fichiers (`transferts/`). | `LISEZ_MOI.md` §2 quater ; [`modeles/EXECUTANT_SERVEUR.md`](modeles/EXECUTANT_SERVEUR.md) §5 |
| **exécutant serveur** | un programme déterministe sur ton serveur de production : il exécute les ordres d'une liste blanche et pousse un compte rendu. Aucune IA dans le chemin du déploiement. | `modeles/EXECUTANT_SERVEUR.md` ; `modeles/METHODE.md` §4 bis |
| **exécutant local** | un domaine à lui : une session Claude Code ouverte sur ton PC, qui exécute sans décider les demandes des CdP, en séances (de nuit souvent) ; le dialogue par fichiers en reste le repli. | [`modeles/EXECUTANT_LOCAL.md`](modeles/EXECUTANT_LOCAL.md) |
| **pont** | ce que l'application Claude offre à la session du CdP pour ta machine : dossiers reliés, terminal s'il est offert, écran que tu valides. | `modeles/METHODE.md` §1 ; `DEPENDANCES_CLAUDE.md` |
| **repli** (ligne de repli) | ce qui sert quand la voie normale manque : la ligne que tu colles dans une conversation neuve quand le CdP ne peut pas lancer de sous-agent ; l'exécutant local quand le pont manque ; la remise du livrable quand l'exécutant serveur est muet. | `modeles/COMMANDE_DEV.md` §B ; `modeles/EXECUTANT_LOCAL.md` |
| **mode A / B / C** | trois façons de s'organiser : A, un CdP ; B, des modules indépendants, un CdP chacun ; C, des modules liés, un CdP par domaine et une coordination. | `LISEZ_MOI.md` §2 bis, §3 ter |
