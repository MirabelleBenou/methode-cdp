# L'exécutant local — Claude Code sur le PC du porteur · v3
### 19 décembre 2026 (v3) · éprouvé sur un projet réel (des nuits de captures d'écran d'un jeu installé sur le PC, des sondes, des relevés)

> **Ce qui change depuis la v2.** La v2 décrivait un repli, piloté par fichiers, pour quand le pont de l'application
> Claude ne s'offrait pas. Sur le premier projet, le travail au PC est devenu assez long et assez régulier (des nuits de
> captures, des sondes d'un jeu installé) pour mériter **un domaine à lui** : une session Claude Code au PC, qui exécute
> sans décider, avec son checkpoint, sa file et ses demandes. Le pont reste la voie pour un geste court du CdP ; le
> dialogue par fichiers de la v2 reste le repli (§6).

*Pour le travail qui doit tourner **sur le PC du porteur** (un jeu, une application installée, l'écran, un matériel) et que
le CdP, dans le cloud, ne peut pas exécuter. Le reste de la méthode ne change pas : le CdP cadre et réceptionne,
l'exécutant exécute, le porteur décide.*

---

## 1. Quand s'en servir

- **Un geste court du CdP sur la machine** (lire un fichier, une capture, une commande) : le pont de l'application
  Claude, quand la machine est reliée (méthode §1). Ce document ne sert pas.
- **Un travail long, répété ou de nuit** (des heures de captures, un relevé sur tout un jeu, une suite de sondes) :
  **l'exécutant local**, un domaine à lui (§2), une session Claude Code ouverte au PC.
- **Ni pont ni session Claude Code** : le dialogue par fichiers de la v2 (§6).
- Un lot qui ne touche que du code dans un dépôt reste au dev en sous-agent, dans le cloud (méthode §5).

## 2. Les rôles

| | fait | ne fait pas |
|---|---|---|
| **CdP d'un domaine, ou la coordination** | écrit la demande (`DEMANDE.md`) au dépôt des lots ; l'inscrit à la file de l'exécutant ; lit le résultat ; re-mesure à froid ; décide de la suite | n'exécute rien sur le PC |
| **Exécutant** (Claude Code au PC, Opus) | lit la demande au dépôt, l'exécute, écrit `RESULTAT.md` et ses journaux, pousse ; fait lui-même les gestes à l'écran ; tient son checkpoint et sa file | ne décide rien hors de la demande : un point ambigu est un arrêt consigné |
| **Le porteur** | ouvre la session et colle la ligne fixe ; recopie les réglages quand ils changent ; fait les gestes que l'exécutant ne peut pas faire (une surcouche à fermer, une autorisation) | ne relaie pas les messages ; ne lance ni script ni commande |

- **La file de l'exécutant** se remplit par les CdP et la coordination, chacun par un chantier `pour:` l'exécutant.
  Elle se range **du plus court au plus long, regroupée par mise en place** (ce qui demande le même jeu ouvert, la même
  carte, le même réglage passe ensemble).
- **Un plan de nuits** (par la coordination) quand la file dépasse une nuit : chaque nuit tient dans une fenêtre fixe
  (par exemple de 21 h à 10 h), jamais une « nuit de 35 heures » ; le plus long en dernier.
- **Toute réponse au porteur dans sa langue.**

## 3. L'espace du projet sur le PC

**Jamais dans les dossiers d'une application** (jeu, logiciel) : tout vit sous `<racine>\<Projet>\`, créé par le CdP —
`<racine>` est un dossier à toi, le même pour tous tes projets (par exemple `D:\Claude_AI`).

```
<racine>\<Projet>\
  Exec_PC\     le dossier où s'ouvre la session de l'exécutant (.claude\settings.json, les clones)
  <domaine>\   les outils et les données d'un domaine (scripts, config.json local, sorties)
```

- **Les demandes et les résultats vivent au dépôt des lots** (`lots/pc-<nom>/DEMANDE.md`, `RESULTAT.md`, journaux),
  jamais seulement sur le PC : un CdP les lit sans le pont.
- **Les fichiers lourds** (images, archives) passent par le pont d'échange du dépôt d'ordres (`transferts/<domaine>/`),
  par un clone jetable, jamais gardé à demeure.
- **Les chemins propres au PC** (installation de l'application, taille d'écran) vont dans un `config.json` local, ignoré
  par git, jamais en dur dans un code publié.
- Seule exception aux dossiers d'une application : ce qu'elle impose de placer chez elle (un hook, une ligne de
  configuration), avec sauvegarde du fichier modifié et une ligne ajoutée au plus.

## 4. La session et ses séances

- **Le lancement** : le porteur ouvre une session neuve dans l'onglet Code de l'application de bureau, sur le dossier de
  l'exécutant, **en mode automatique** (le mode qui demande seulement les actions risquées ; jamais le mode qui ignore
  toutes les autorisations), et colle la ligne fixe de l'exécutant (`domaines.yaml`).
- **Les réglages** (`.claude\settings.json`) sont larges mais bornés : le shell permis ; refusés, effacer un fichier,
  forcer un push, poser un tag, réécrire l'historique, redémarrer la machine (l'éteindre peut rester permis, pour une
  nuit qui finit seule). Ils vivent au dépôt des vivants ; **le porteur les recopie quand ils changent** : une session
  n'écrit pas ses propres réglages.
- **L'exécutant n'efface rien** : ce qui doit partir se déplace dans un dossier `_a_effacer\` que le porteur vide.
- **Une session, plusieurs séances** : une session enchaîne séances, nuits et demandes tant que son contexte le permet ;
  chaque séance a son entrée de chantier, le témoin reste celui de la session. **Ni seuil ni mesure de contexte** : la
  compaction automatique s'en charge.
- **Une compaction** : la dire au porteur en tête de réponse ; relire **depuis le dépôt** la demande en cours, le §0 et la
  file du checkpoint ; vérifier au PC (fichiers, processus, `git status`) ce qu'on croit fait ; puis continuer, nuit
  comprise. Un script lancé n'en souffre pas.
- **Pousser avant d'agir** : le résultat de ce qui précède est poussé avant tout geste de la nuit ; un script long
  s'attend jusqu'à sa fin, sans relever l'avancement en boucle.
- **En mode automatique, une action jugée risquée est bloquée sans question** : la nuit, c'est un arrêt consigné au
  résultat ; le plan de séance met ce qui demande le porteur aux heures où il est là.

## 5. Les demandes et la file

1. Le CdP (ou la coordination) écrit `lots/pc-<nom>/DEMANDE.md` au dépôt des lots : le but, les étapes, ce qui compte
   comme réussi, les contrôles à faire avant le gros du travail, ce qui arrête, la durée estimée.
2. Il ouvre un chantier `pour:` l'exécutant et le fait inscrire à sa file (§2).
3. L'exécutant, à sa séance : **un contrôle d'abord** (un échantillon du résultat, regardé avant le gros du travail —
   c'est là qu'on voit une fenêtre devant le jeu, une échelle fausse) ; puis le travail ; puis `RESULTAT.md` (qui
   commence par « Ce dont je ne suis pas sûr ») et les journaux, poussés.
4. **Un échec avec sa cause corrigée se relance seul** ; une étape ratée se relance telle quelle, pas une autre.
5. Le CdP lit le résultat, **re-mesure à froid**, et décide de la suite.

## 6. Le repli par fichiers

Quand ni le pont ni une session Claude Code ne s'offrent au CdP, la v2 reste valable : un dossier `sync\` où
l'exécutant écrit `STATUS.txt` (une ligne horodatée réécrite à chaque étape) et `QUESTION.txt`, où le CdP écrit `GO.txt`
et `ANSWER.txt`, interrogé toutes les 5 s ; aucune question dans le chat de l'exécutant une fois la synchro lancée ; le
CdP regarde le contrôle avant de donner le feu vert ; le porteur colle une ligne par cadrage ou addendum.

## 7. Pièges vus

- **Une notification pendant une capture la gâche** : la bannière d'une application (« tâche terminée ») a perdu une
  passe entière de nuit. Avant d'armer une nuit : les notifications coupées et « Ne pas déranger » actif — sinon, le
  demander au porteur et ne pas armer ; ne pas écrire au porteur pendant une passe.
- **Les surcouches** (logiciels de souris, d'éclairage, de clavier) se posent sur les captures : fermées avant ;
  l'exécutant ne peut souvent pas les arrêter lui-même, c'est un geste du porteur, suivi d'une capture de contrôle.
- **Un écran en veille qui décroche** fait changer la taille de la fenêtre de l'application : une nuit remet la fenêtre
  elle-même avant chaque passe.
- **Un fichier de commande laissé derrière** (un ordre « quitter » posé pour une nuit) agit sur la session suivante :
  avant de lancer l'application, rien en attente dans le dossier des commandes.
- **Les fins de ligne** : un clone Windows écrit en `CRLF` par défaut ; les vivants s'écrivent en `LF` (`core.autocrlf=false`
  dans les clones de l'exécutant), contrôlés avant chaque push.
- **Une autorisation demandée la nuit n'a personne pour y répondre** : ce que la séance demande (écrire dans le dossier
  d'une application, un réglage) se demande le jour, ou attend la séance suivante.
