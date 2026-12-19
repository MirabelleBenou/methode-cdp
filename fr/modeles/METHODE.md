# MÉTHODE — <Projet> · v1
### <date> · <nom de la session de CdP> · tirée du package méthode CdP v<n>

*Comment un lot se décide, se construit, se réceptionne et se clôt.*
- *Elle change par version, après un lot qui l'a prise en défaut ; chaque version cite les décisions du registre qui la
  fondent.*
- *Le côté du dev est au `PROMPT_DEV_<P>.md`, à la racine du dépôt de code (`<Projet>-App`) — du dépôt `<Projet>-Lots`
  quand le code est public.*
- *Elle prime sur la skill `methode-cdp`, qui porte la partie commune à tous les projets.*
- *Les termes (témoin, file, lot, livrable, vivants…) sont définis au [`GLOSSAIRE.md`](../GLOSSAIRE.md) du package méthode.*
- *Elle ne porte que ce qui vaut pour tous les domaines : tous les CdP la relisent, et sur le premier projet 40 % de son
  texte ne servait qu'à un seul produit (mesures, maquette, banc, pièges d'écran). **Ce qui est propre à un produit va à
  sa fiche produit** (celle que tient la coordination quand un produit a plusieurs CdP) **ou au checkpoint de son
  domaine** — un paragraphe suffit ici pour y renvoyer.*

> **Mode d'emploi du modèle** — ce qui est en clair est générique : le garder. Ce qui est entre `⟨…⟩` est propre au
> projet : le remplir à l'amorçage, ou au premier lot qui le décide. À la copie, les liens vers le package se mettent en
> texte simple. Supprimer cet encadré.

**Les dépôts** :

| dépôt | porte | qui y écrit |
|---|---|---|
| `<owner>/<Projet>` (privé) | les vivants : cette méthode, le plan, le registre, `chantiers.yaml`, le checkpoint, les attendus et les scripts du CdP | les sessions de CdP seules |
| `<owner>/<Projet>-App` (⟨privé / public⟩) | le code à la racine (l'archive de déploiement est `git archive` du commit de livraison), le banc dans `banc/` ; ⟨privé :⟩ le prompt du dev et `lots/<version>/` | le CdP sur `main` et pour le cadrage ; le dev sur la branche de son lot |
| ⟨code public seulement :⟩ `<owner>/<Projet>-Lots` (privé) | le prompt du dev, `lots/<lot>/` — **jamais au dépôt public** | le CdP (cadrage, addenda) ; le dev (arrêts, rapport) |
| ⟨serveur de production avec un exécutant serveur :⟩ `<owner>/<Projet>-Ordres` (privé) — le dépôt d'ordres, **et le pont d'échange de fichiers** (`transferts/`) | `ordres/<id>.json`, `resultats/<id>.md`, le format des ordres en `LISEZ_MOI.md` (§4 bis) ; `transferts/<domaine>/<édition>/` : les données produites en session, le temps d'être servies | le CdP (les ordres, et les transferts : celui qui produit la donnée) ; l'exécutant serveur (les comptes rendus) ; **jamais le dev** |

⟨Plusieurs dépôts de code :⟩ ils partagent **un seul `<Projet>-Lots`**, et chaque lot y porte un préfixe de module
(`lot/<préfixe>-<lot>`) ; le code part du dépôt du module, sur `lot/<lot>` ([`3_GITHUB.md`](../3_GITHUB.md) §6 C).

---

## §1 · Qui fait quoi

- **Le porteur** décide et valide : à l'écran quand le lot a une maquette (le CdP la lui montre), sinon en production. ⟨Avec un exécutant
  serveur : il ne dépose plus rien ; il dit « go » en nommant l'action, puis valide (§4 bis).⟩
  - ⟨S'il lit sur tablette ou téléphone, sans Python : **tout fichier se régénère chez Claude** ; on ne lui fait
    jamais lancer un script ni une commande⟩.
  - On lui écrit court, en **options numérotées avec une recommandation**.
  - **Un texte qu'il colle se remet prêt**, sans champ à remplir ; s'il dépend d'une valeur à venir (un hash, un
    numéro d'arbitrage), la session qui la produit le remet complet.
  - Chaque réponse où le CdP a tranché sans lui finit par **« Décidé sans toi : … »**.
  - **Une décision purement technique peut lui être déléguée** : le CdP tranche, la note au registre et la dit dans sa
    réponse.
- **Le CdP** (Opus, session longue) décide avec le porteur, écrit le cadrage, lance le dev, réceptionne et clôt. Il raisonne
  en développeur **et** en designer : il recommande sur le code et sur le visuel.
  - **Il n'écrit aucun code du livrable ni du banc. Ni dans un cadrage** : un cadrage porte des règles, des critères et
    les textes que l'utilisateur lira, jamais le code tout écrit. Une empreinte qu'on ne prédit pas sans écrire le code
    se prend au compte du dev. *Seule exception, assumée : la retouche de fichiers statiques que sa maquette a déjà
    fixés (§3 bis).* *Pourquoi : sinon le CdP devient l'exécutant, et son texte et le code livré se désynchronisent.*
  - Il écrit ses **scripts jetables** de mesure, de sonde ou de maquette, qui ne se transmettent jamais au dev.
  - Il peut éditer la **documentation** en direct, sur l'autorisation du porteur.
  - **Les guides de style, le registre et les documents de conception sont tenus par le CdP seul**, après validation du
    porteur ; le dev n'y touche jamais.
- **Le dev** (une session neuve par lot) construit, mesure à froid et livre. **Le modèle par défaut est à la table du
  §6 ; Opus pour** ⟨le moteur de calcul, une migration délicate, la rédaction…⟩.
  - **Le CdP le lance lui-même, en sous-agent de sa session** : le dev part **sans le contexte du CdP**, avec pour seule
    instruction la commande du §2. Son rapport et ses arrêts reviennent au CdP. **Le porteur ne parle qu'au CdP, et le dev
    non plus : il ne parle qu'au CdP**, par ce qu'il pousse et par sa réponse finale ; le porteur ne le lit pas.
- **L'outillage est du code** : un outil manquant se commande par un **lot d'outillage**, avec un cadrage court. Le
  banc est tenu par le dev.
- **Plusieurs CdP peuvent travailler en même temps**, un par domaine, sur les mêmes vivants : §1 bis.
- ⟨**L'exécutant serveur** (un programme sur le serveur de production) déploie les ordres du CdP ; il ne décide rien
  (§4 bis).⟩
- **La machine du porteur** (un jeu, une application, l'écran) : **la session du CdP y travaille elle-même, par le pont** de
  l'application Claude — dossiers reliés (lire, écrire), terminal s'il est offert, écran par l'usage de l'ordinateur,
  Le porteur validant l'accès dans la conversation du CdP. **L'exécutant local**, piloté par fichiers
  ([`modeles/EXECUTANT_LOCAL.md`](EXECUTANT_LOCAL.md) du package), **n'est plus que le repli**, quand le pont ne s'offre pas : il s'est bloqué
  quand le porteur était loin de sa machine. Tout reste sous le dossier du projet, jamais dans ceux d'une application ; **un
  chantier qui demande la machine est en dette tant que le porteur n'y est pas**. Par le pont :
  - **avant tout usage de l'écran, les logiciels qui dessinent par-dessus sont fermés** (surcouches d'un clavier, d'un
    éclairage, d'un pilote) — par le terminal s'il est offert, sinon par le porteur : avec une surcouche, l'outil d'écran ne
    voyait qu'un gris uni et ni clics ni touches ne passaient ;
  - **piloter une application du PC sans terminal suit une note écrite une fois** au projet, que tout CdP lit avant une
    séance ;
  - **un travail long sur le PC est armé pour finir seul** (une nuit de captures, une sonde, un rendu) : le pont s'est coupé
    sans prévenir au bout de quelques heures, PC allumé ; il sert à lancer le travail et à relire ses journaux, jamais à le
    tenir en vie. Le CdP vérifie le pont au début de chaque séance et dit au porteur en une ligne s'il manque.
- Les **contrôles mécaniques** appartiennent au CdP et au dev ; les **contrôles visuels** au porteur.

---

## §1 bis · Plusieurs CdP en même temps ⟨plusieurs CdP⟩

*Une extension (`NOYAU.md` §6) : seul avec un CdP (mode A), cette section ne s'applique pas — la supprimer de la
méthode du projet. La règle de la version est au §2 (étape 6), le témoin au §6 : tous les modes les portent.*

*À deux, « `git pull` avant d'écrire » suffit. À quatre, des numéros de décision sortent en double, des compteurs
dérivent, des versions se répartissent par des messages que le porteur relaie (premier projet, quatre CdP en parallèle).*
*Un seul CdP, des modules indépendants, ou des modules liés avec un coordinateur : ce qui s'applique dans chaque cas est
au `LISEZ_MOI.md` §2 bis du package méthode.* **Le nombre de sessions de CdP ne se demande pas au porteur** : une session
porte un domaine ou une suite de features, les passations font le reste.

**Six principes** :
1. **Un CdP en activité = un domaine = un checkpoint à lui.** Personne n'écrit dans le checkpoint d'un autre.
2. **Ce qui est partagé s'écrit en ajout seul** (registre, plan, `chantiers.yaml`) : aucun récapitulatif réécrit,
   aucune ligne « dernière mise à jour », aucune version d'en-tête sur un fichier partagé — l'historique est dans git.
   **Avant de pousser `chantiers.yaml`** : il finit par un saut de ligne, il se relit en YAML, l'ajout ne s'est pas collé
   à la dernière ligne d'un autre domaine, et **le tableau se régénère sans arrêt** (`generer_tableau.py`) — une valeur
   hors liste (une priorité mal écrite) l'arrête, et le bloque pour tous les domaines.
3. **Ce qui ne se prend qu'une fois se prend par un push** (un numéro de décision, un livrable) : un push refusé est la
   seule opération atomique dont on dispose.
4. **Ce qui se calcule ne s'écrit pas** : totaux, tableau. Après un conflit, on régénère ; on ne fusionne jamais à la main.
5. **Un fichier qui n'est pas en ajout seul a un seul propriétaire** : cette méthode, le prompt du dev, le README des
   vivants, le package méthode et la skill appartiennent à **la session de coordination** (Opus-Coordination) quand il
   y en a une ; **sans coordination (mode B), au premier CdP**.
6. **Un commit ne porte que les chemins de celui qui l'écrit**, dans tout dépôt partagé (les vivants, le dépôt des
   lots) : `git add` nomme ses chemins (le dossier de son lot, son checkpoint, les fichiers où il ajoute), jamais
   `git add -A`, `git add .` ni `git commit -a` ; avant le push, `git diff --cached --name-status` ne montre que ses
   chemins — un `D` ou un `M` hors des siens arrête tout. *(Cas vécu : un commit a supprimé seize fichiers de deux autres
   domaines.)*

**Les domaines** : ⟨une ligne par CdP — son nom (`Opus-CdP-<Produit>[-<Module>]`, un module seulement quand un produit
a plusieurs CdP), ce qu'il porte, son checkpoint (`<Dossier>/CHECKPOINT_<PRODUIT>_<MODULE>.md`) ; plus le coordinateur et
son checkpoint⟩. Le README des vivants porte la même table, avec la ligne de reprise de chacun ;
**`Methode/domaines.yaml`** (modèle `modeles/domaines.yaml` du package) la porte sous la forme que lit le vérificateur
(contrôle 9) : un domaine, son CdP, son checkpoint, le titre de la section de sa file (§6), ses modules. **La
coordination a sa ligne dans les trois, comme un domaine** : elle a une file comme les autres
(`Methode/CHECKPOINT_METHODE.md`). **Le coordinateur tient les trois au même pas** : un domaine ouvert ou fermé les
change tous. **Une section de file renommée change la ligne `file:` du domaine dans le même commit, par le CdP qui la
renomme** — la seule ligne de la table qu'il touche ; un `file:` vide est un écart du domaine, que le vérificateur
signale.

**Ouvrir un domaine** : le porteur dit au coordinateur ce qu'il veut faire ; le coordinateur donne la ligne fixe d'un domaine
existant au témoin libre, ou ouvre le domaine (ligne ici, au README et dans `Methode/domaines.yaml`, checkpoint amorcé, chantiers rattachés), puis
donne le titre et la ligne de chaque CdP — ou lance la session par une tâche planifiée ; il signale les recouvrements
(versions partagées, fichiers communs). Un produit à plusieurs CdP de modules garde une **fiche produit** (le commun :
rituel, banc, circuit, pièges ; jamais l'état : la version en production se lit au journal du plan, le lot en vol de
chaque livrable dans `chantiers.yaml`), tenue par le coordinateur. Le coordinateur ne cadre aucun lot de produit ; **il cadre et lance les lots d'outillage de la méthode et
des vivants** (`verifier_vivants.py`, `generer_tableau.py`, `archiver_chantiers.py`, l'arbitre et le contrôleur — `Methode/ARBITRE.md` et
`Methode/CONTROLEUR.md`, tirés de [`modeles/ARBITRE.md`](ARBITRE.md) et [`modeles/CONTROLEUR.md`](CONTROLEUR.md) du package).

**Fermer un domaine** : un domaine fini ou en sommeil se ferme sur décision du porteur, entre deux lots. Le coordinateur
(en B, le CdP qui tient la méthode) marque son checkpoint « clos » (il reste comme référence), retire le domaine de la
table aux trois endroits, rattache ses chantiers ouverts à un domaine qui vit (un chantier `pour:` à son CdP) et note la
décision. Passer d'un mode à l'autre, dans un sens ou dans l'autre : `LISEZ_MOI.md` §3 ter du package.

**Les numéros de décision** : avant d'écrire une entrée, pousser seule, sur `main`, la ligne
`| **R<n>** | *réservé — <CdP>, <date>* | | |` après la dernière entrée. Push refusé → `git pull`, numéro suivant ;
accepté → l'entrée se rédige à sa place. Une entrée ne porte pas de total : elle marque `[exécution +1]` ou
`[inverse +1]` (§5).

**Un livrable, un seul lot en vol** (le livrable est le dépôt de code d'où sort la release ; sa version se calcule au
§2, étape 6) : le lot en vol porte dans `chantiers.yaml` `statut: en-vol`, `cdp:` et `livrable:`, et pousser cette entrée
prend le livrable (un train de lots le garde jusqu'à sa validation : §2 bis). **Prendre se vérifie avant et après le push** : `git pull` juste avant ; aucune autre entrée `en-vol`
ne porte ce livrable ; push de la prise ; puis le vérificateur (contrôle 8) sur le dépôt à jour. Deux prises : celle
poussée la seconde (l'ordre des commits de `chantiers.yaml`) rend la sienne — `a-cadrer`, `attend:` l'autre — avant tout
lancement de dev. *(Cas vécu : deux CdP ont pris le même dépôt à quatre minutes d'écart ; le second a fusionné le premier,
la livraison de l'autre a dû être rejouée et son go redemandé.)* **Un autre lot du même livrable est suspendu**, même s'il vient d'un autre CdP : il reste `a-cadrer`
avec `attend: <id>`, sans cadrage poussé, branche ni dev, jusqu'à ce que le premier soit validé en production et
fusionné (ou, pour un livrable publié par release, fusionné après réception — §2, étape 6 ; ou abandonné sur décision
du porteur). **Un lot suspendu qui reprend recalcule sa version**, refait sa base et ses attendus. **L'étude et le pré-cadrage restent libres** : le pré-cadrage (règles, critères, textes, sans version ni
attendus) peut se pousser au dépôt des lots, sous `lots/<lot>/PRECADRAGE.md` ; il devient le cadrage quand le lot prend
le livrable. Un fichier d'un autre livrable se déclare (`touche:`). Un lot sans release (une sonde, une étude jouée, de
la documentation) ne porte pas de `livrable:`.

**Une ressource partagée se prend comme un livrable** : la machine du porteur et ce qu'elle fait tourner pour un lot
(l'exécutant local, un jeu, un logiciel piloté) n'accueillent qu'un lot à la fois, quel que soit son domaine. Le lot qui
l'occupe porte `ressource: <nom>` dans son entrée `en-vol` ; un autre attend (`attend: <id>`), l'étude et le
pré-cadrage restant libres. Elle se libère quand l'exécutant a rendu son dernier rapport et que le CdP l'a réceptionné.

**Entre CdP** : un signalement pour un autre domaine devient un chantier de son module, `statut: a-cadrer`,
`pour: <CdP>` ; **après chaque `pull`, un CdP lit les entrées `pour:` qui le visent**. Le porteur ne relaie plus. Une leçon
générique est un chantier `module: methode`, `pour:` la session de méthode. **Les constats de l'arbitre** vont aux CdP de
la même façon, en chantiers `pour:` : son action GitHub n'échoue que s'il est en panne, et **le contrôleur en fait chaque
semaine le point au porteur** (`CONTROLEUR.md` §1, point 9). **Un changement de méthode qui touche un CdP
en activité** lui parvient par un message prêt à coller, remis au porteur, et le coordinateur vérifie ensuite sa réponse
sur le dépôt ; un CdP au témoin libre le trouve par un chantier `pour:` à sa reprise.

**Le témoin de la coordination** (§6, « Le témoin ») : elle garde son témoin entre deux travaux, parce que le porteur la
consulte pour rouvrir un chantier ou prendre une ligne fixe et qu'elle peut rester des jours sans commit (l'arbitre
la signalait comme une session oubliée, à tort). Le contrôle de silence des témoins l'exclut ; ses autres contrôles
(checkpoints, taille) restent ; **elle passe la main à la mesure de son contexte (§6), pas au silence**.

**Le titre de la session** : `<nom du CdP> · <chantier en cours>`, changé à chaque chantier ; `-2` pour un second CdP sur
le même domaine, avec son propre checkpoint. La session se renomme si elle le peut, sinon elle donne le titre au porteur
en tête de réponse.

**Un second CdP sur un même produit est temporaire** : il sert à vider une longue file. Il prend des groupes de chantiers
entiers (§6, « La file »), **ne prend aucun chantier nouveau**, et se ferme quand sa file est vide — passation, domaine
fermé, le reste revient au premier. Un livrable n'ayant qu'un lot en vol, **le gain vient de l'étude et du pré-cadrage
faits pendant le lot de l'autre**, pas de deux devs en même temps.

---

## §2 · Le cycle d'un lot

1. **La décision**, avec le porteur, notée au registre à la clôture. Pour un travail structurant, la spec ou le design est
   validé avant toute exécution.
2. **La mesure, puis le cadrage** (§3), et la maquette du CdP s'il y en a une (§3 bis).
   - **Les attendus de la réception se calculent au cadrage**, dans `<Dossier>/attendus/<version>/` du dépôt des vivants
     — jamais dans un dépôt que le dev doit lire ; **le dev ne les lit pas : c'est une règle de son prompt, pas un mur**
     (le sous-agent, ci-dessous). Une livraison simulée du CdP peut servir à les calculer : **elle ne se
     transmet jamais**. **Seulement quand le lot produit des valeurs que la réception doit comparer** (un calcul, un
     fichier de sortie, un format) : un lot d'écran se prouve par un contrôle d'écran, un lot de documentation par ses
     critères — pas de dossier d'attendus vide.
   - **Le CdP pousse le cadrage sur la branche du lot** : `lot/v<X.Y>`, partie de la tête de `main` (ou, pour le correctif d'une
     version remise, de la tête de la branche de ce lot : étape 6), qui ne porte qu'un commit de plus,
     `lots/v<X.Y>/CADRAGE.md` (et sa maquette). Le cadrage nomme ce commit de base **et sa branche**. *(Un livrable
     publié par release n'a pas de version de release par lot (hors son numéro de dev) : `v<X.Y>` se lit alors `<nom du
     lot>` dans ce document, §2, étape 6.)*
   - **Le CdP lance le dev** : outil `Agent`, en arrière-plan, **le modèle et le mode d'effort du cadrage**, et une
     commande en quatre parts (modèle : [`COMMANDE_DEV.md`](COMMANDE_DEV.md)) — qui il est et ce qu'il exécute ; les conditions pratiques,
     qui priment sur le cadrage ; les arrêts ; sa réponse finale. **Les conditions durables sont au prompt du dev** (dépôts
     déjà rattachés ; clones dans `/home/claude/dev_<lot>/`, jamais aux chemins des copies du CdP ; push sur les seules
     branches du lot ; aucun processus laissé en arrière-plan) : **la commande ne redit que ce qui change d'un lot à
     l'autre**. Pendant que le dev travaille, **le CdP ne touche pas aux chemins qu'il occupe**. **Le dev ne parle qu'au
     CdP.** **Le sous-agent hérite des dépôts et du disque du CdP** : ce qu'il ne lit pas — les attendus, le dépôt d'ordres
     (§4 bis), les copies du CdP — est **une règle de son prompt, pas un mur**.
   - **Le dev pousse sa branche à chaque étape** (clone, construction, contrôle, livraison) : la mort de la session du
     CdP — limite d'usage, plantage, passation — ne doit pas emporter le travail du sous-agent ; une session neuve le
     reprend depuis la branche.
   - **Repli** : si le CdP ne peut pas lancer de sous-agent, il donne au porteur une ligne à coller au mot près, avec
     au-dessus « **⟨modèle⟩ · ⟨effort⟩ · conversation neuve** » (ceux du cadrage) ; le prompt du dev dit alors au dev de
     dire seulement au porteur, en une phrase, quand il s'arrête ou livre.
   - **Garde-fou** : un sous-agent consomme le crédit de la session du CdP ; la passation se mesure toujours.
   - ⟨**extension : dev externe** (`NOYAU.md` §6) — un exécutant qui n'est pas un sous-agent Claude (un autre outil
     d'IA, une personne) : **le porteur le déclenche**, le CdP ne le lance ni ne le relance ; il ne parle au CdP que par ce
     qu'il pousse, et le porteur fait le lien. Le CdP le réceptionne à froid et constate sa ligne d'attribution (le contrôle du
     modèle au témoin ne le vise pas). **Le lot a deux parties** : le dev interne livre d'abord, le CdP réceptionne, puis
     pousse `CADRAGE_EXT.md` sur la même branche (le commit de départ, l'interface entre les parties) ; les fichiers de
     l'exécutant portent le suffixe `_EXT` ; une version, une réception finale. Son prompt :
     [`modeles/PROMPT_DEV_EXTERNE.md`](PROMPT_DEV_EXTERNE.md), écrit depuis le projet réel — **un prompt tiré de la copie
     publique du package s'aligne avant usage** : la publication change des noms et des chemins. **Le périmètre de confiance se nomme par acteur** :
     un exécutant autorisé par un tiers (un employeur, sur ses données) ne rend pas le dépôt digne de cette autorisation ;
     ce qu'un acteur a le droit de voir ne passe jamais par un acteur qui ne l'a pas — le dépôt, lu par Claude, en est un —,
     et une mesure faite sur ces données se rapporte en nombres seulement. **Le banc ne tourne que sous ⟨Linux⟩** : un
     exécutant qui ne peut pas le rejouer teste aux mêmes versions dans un environnement à part, ou chaque écart coûte un
     aller-retour par le porteur.⟩
3. **Un arrêt du dev** : le dev pousse sa branche et la raison (`ARRET_<n>.md`). Le CdP la lit au dépôt, pousse
   `ADDENDUM_<n>.md` sur la même branche et relance le dev **par message** (le même sous-agent s'il est joignable, sinon
   un neuf, qui lit aussi les arrêts et rapports précédents). **Un addendum ne reprend jamais un lot remis au porteur**
   (étape 6).
   - **Une maquette demandée au dev passe par un arrêt** : il rend, pousse les images et `lots/v<X.Y>/MAQUETTE_<n>.md`
     (une ligne par image, l'empreinte du code rendu) sur la branche du cadrage, et s'arrête. **Le CdP regarde les images,
     les montre au porteur, puis relance le même sous-agent par message avec le verdict du porteur, mot pour mot.** Un
     changement demandé qui reste dans le cadrage fait un nouveau tour (`MAQUETTE_<n+1>.md`) ; un changement qui toucherait
     ce que le cadrage dit immobile repasse par le cadrage. Validée, la maquette fixe l'empreinte du code : le dev n'y
     touche plus d'une ligne. *(Le prompt du dev disait encore au dev de montrer la maquette au porteur : chaque lancement
     devait le corriger à la main.)*
4. **La livraison** : le commit de livraison, puis `RAPPORT_DEV.md` dans un commit à part.
5. **La réception** (§4), puis le verdict au porteur, avec la prédiction pour la production, et **le livrable remis tel
   quel**, sous son nom exact, avec son sha256 — ⟨avec un exécutant serveur : **déployé par un ordre** (§4 bis), la
   remise devenant le repli⟩.
6. **Une livraison = un nouveau numéro, et la version.** Ce qui est remis ou déployé porte un numéro jamais pris. Un
   correctif ou des retours d'essai après une remise font **un lot de la version suivante**, qui garde le livrable (le
   dépôt de code d'où sort la release), sur sa propre branche **partie de celle du lot remis** (le cadrage la nomme comme
   base), dans la même session de dev si elle est encore ouverte ⟨; le script `release` y donne la version suivante, sans
   numéro tapé. **Seul cas de forçage** : le porteur abandonne la version remise, le lot suivant part de `main` et son
   cadrage écrit `release --set <version>` à la valeur de la règle ci-dessous ; le dev n'emploie `--set` que s'il est
   écrit au cadrage, avec sa valeur⟩. **L'addendum sous la même version ne sert que tant que rien n'a été remis ni
   déployé** : lever un arrêt, corriger un écart de la réception.
   **Personne ne décide d'un numéro à l'avance** : aucun checkpoint, chantier, étude ou message n'annonce « telle version
   pour tel lot ». **Le livrable et sa version — deux régimes, selon le livrable** :
   - **déployé à chaque lot** (une application en production, son agent, le déployeur) : la version se calcule quand le
     lot prend le livrable, avant sa branche : **la plus haute version portée par une branche de lot (`lot/…`) ou par une
     entrée de `chantiers.yaml`, ouverte ou archivée, remise ou refusée, plus un** (le journal du plan ne s'écrit qu'à la
     clôture : il ne voit pas un lot refusé), jamais « la version de `main` plus un » — une version remise puis refusée
     n'est pas fusionnée, `main` est encore à la précédente, et la redonner ferait deux livraisons sous un même numéro.
     **Calculée par la règle, annoncée au cadrage** : elle s'écrit alors dans `version:` de l'entrée en vol et dans le
     cadrage. **Le contrôle 4** de `verifier_vivants.py` le vérifie pour le lot en vol (sa version passe toute autre
     version de son livrable, archives comprises) ; le contrôle 7 ne vérifie que l'accord du journal et des chantiers ;
   - **publié par release** (un outil que l'on télécharge en paquet) : **le lot ne porte pas de version de release** (ni
     numéro au cadrage) ; **sa branche est `lot/<nom du lot>`** (et son dossier `lots/<nom du lot>/`) au lieu de
     `lot/v<X.Y>` ; il complète la section « Unreleased » du `CHANGELOG` (et les fichiers à télécharger, s'il y en a) —
     c'est cette entrée que la porte P8 du prompt du dev vérifie — et **libère le livrable à sa fusion, après
     réception**. ⟨Servi avant la release (déployé sur un serveur par un ordre), le lot porte **le numéro de dev**
     `<PRÉFIXE>-V<x.y.z>+<n>` : la dernière release, et `n` la plus haute valeur déjà prise depuis elle, plus un, calculée
     quand le lot prend le livrable et écrite dans `version:` ; `n` repart à 1 après chaque release et ne présume pas du
     numéro suivant ; il s'affiche sur le serveur, jamais dans une release publiée.⟩ **La release se fait à la demande du
     porteur, par l'action du dépôt** (modèle `modeles/depot-app/` du package : `.github/workflows/release.yml` et
     `outils/release.py`) — une session ne peut ni poser un tag ni créer une release, elle peut pousser une branche :
     le CdP fixe le numéro par la règle du `CHANGELOG`, renomme la section, refait les paquets en une passe, prépare le
     tag, le commit, les notes et les fichiers, et finit sa remise par la ligne `go release <TAG> <commit court>` ⟨avec
     un exécutant serveur : `, et déploie-la`⟩, dans un bloc de code. **À cette ligne seulement** (un « oui » ou un go
     d'ordre ne valent pas), il pousse `release/<TAG>` ; l'action contrôle puis publie, fichiers joints (ses contrôles : en
     tête du script) ; le CdP lit son résultat et le donne au porteur. `release/essai-<nom>` rejoue les contrôles sans rien
     créer, sans go. Un dépôt sans cette action la reçoit d'abord par un lot court. Une release publiée ne se modifie ni ne
     se supprime depuis une session. ⟨**Le serveur suit chaque release, dans la même ligne de go** : l'action verte, le CdP pose l'ordre de
     déploiement du commit de la release ; une release dont l'action échoue ne se déploie pas.⟩ Pour ce régime, la
     validation en production est cette release ; ce qui dépend d'une release (des données déposées sur un serveur)
     attend la release. **Le lot qui produit une telle donnée dérivée l'inscrit à
     l'« Unreleased », sous « À déposer après la release : <quoi, d'où, vers où> »** (modèle `depot-app/CHANGELOG.md`), et
     **la release finit par ces dépôts**, dans le même geste : c'est le CdP qui fait la release qui dépose.

   *Pourquoi deux régimes* : « la version se calcule quand le lot prend le livrable » vaut pour ce qui se déploie à chaque
   lot. Pour une suite que l'on télécharge par release, une release par lot fait du bruit chez ceux qui la téléchargent,
   sans rien leur apporter : on regroupe les lots dans une release que le porteur demande.

   **Le `CHANGELOG` et la grille de version sont communs à tout livrable publié** (modèle `modeles/depot-app/CHANGELOG.md`) :
   l'en-tête dit la règle — le tag `<PRÉFIXE>-V<majeure>.<mineure>.<correctif>` (le préfixe en majuscules seules, que
   lisent le contrôle 4 et l'action), chaque version une release, et ce que
   veut dire chaque chiffre pour l'utilisateur (majeure : une refonte, ou un format de fichier qui casse ; mineure : un
   outil, un écran ou une fonction neufs, ou un changement visible partout ; correctif : des corrections) ; **sous
   « Unreleased », les entrées se posent directement, jamais sous un titre de lot ni de numéro de dev** (une suite à
   plusieurs outils peut les ranger par outil) ; **elles s'écrivent pour l'utilisateur** : un titre en gras, le résultat
   en une ou deux puces, jamais un chemin ni le jargon des lots ; « rien de visible ne change » quand c'est le cas ; un
   « problème connu » quand il en reste un. **Les notes d'une release finissent par le paragraphe « Numéros de
   version »**, l'en-tête du `CHANGELOG` mot pour mot, que l'action vérifie : la page de la release se lit seule.
7. **La validation en production par le porteur**, puis **la fusion** : `git push origin lot/v<X.Y>:main` en avance rapide,
   jamais `--force` ; enfin **la clôture** (§6), une fois par lot. *(Pour un livrable publié par release, il n'y a ni
   version de release (hors le numéro de dev) ni validation en production par lot : la fusion se fait après la réception, et la release, à la demande du
   porteur — étape 6.)*

---

## §2 bis · Le train de lots et le lot rapide

*Ce qui ralentit un projet, une fois les lots bien cadrés, c'est l'attente du porteur entre deux lots, puis le nombre
d'allers-retours dans un lot. Le train règle la première, le lot rapide et la taille d'un lot la seconde.*

- **Le train de lots** : plusieurs petits lots d'un même livrable que le porteur valide d'une seule décision. Le dev les
  enchaîne, chacun parti de la livraison du précédent (sa branche, pas `main`) ; le déploiement et la validation viennent
  à la fin. Le porteur n'est plus le goulot entre deux lots.
  - **Trois lots au plus, chacun d'un sujet, deux au plus** : un lot de train qui en porte quatre s'arrête en route et se
    reprend deux fois ; il se coupe en deux.
  - **Les statuts** : le lot en cours est `en-vol`, ceux qui attendent la validation du train sont `livre`, tous avec
    `train: <nom du train>` ; le livrable reste pris jusqu'à la validation du train (`verifier_vivants.py`, contrôle 8).
  - **Chaque lot se réceptionne comme d'habitude** (§4) et ⟨se déploie aussitôt, sous un seul go du porteur pour tout le
    train, collé une fois au départ, qui nomme le livrable et le train⟩.
  - **La suite entière tourne une fois par train**, au dernier lot, et avant chaque release (§2 ter).
  - **Les petits correctifs voisins partent en train** quand le porteur les valide en une fois.
- **Le lot rapide** : un texte, une règle, un mot à changer — moins de 100 lignes hors tests, sans écran neuf. Il
  se cadre court, et :
  - **le cadrage dit sur une ligne à lui ce que le lot joue de la suite** : « Suite entière : non (lot N du train) »,
    « oui (dernier lot du train, ou release) », ou « CI du commit livré » là où la CI la fait tourner (§2 ter). Exiger la
    suite entière d'un lot qui n'est pas le dernier du train est une faute de cadrage ;
  - **il ne porte que la demande** : un à-côté vu en route (un test instable, une vérification) va à son chantier, jamais
    dans le lot.
- **Cadrer ce qui existe après l'avoir lu** : un cadrage qui demande de déplacer, de retirer ou de changer une chose
  qui existe la cite d'après le code lu à son commit de base (fichier, fonction, ligne), jamais de mémoire. Sinon, le
  dev s'arrête sur un écart que le CdP aurait vu en dix secondes.
- **Le coût d'un lot, c'est son nombre de cycles** : chaque arrêt ou addendum relance le dev, les tests et la CI. Les
  leviers, dans l'ordre : un sujet par lot ; une maquette validée qui fixe aussi les cas limites (une géométrie de coin,
  un texte trop long, un écran étroit) ; des tests rapides (§2 ter).

## §2 ter · Les tests, la suite entière et la CI

*La suite de tests protège ce qui marche ; elle coûte du temps à chaque lot. Ces règles gardent la protection et
rendent le temps.*

1. **La suite entière tourne une fois par train, et avant chaque release** : jamais à chaque lot d'un train. Pendant le
   dev, et pour un arrêt, seulement les tests de l'outil ou du module touché. ⟨Un livrable déployé en production à
   chaque lot (une application dont chaque lot part chez les utilisateurs) garde sa suite entière à chaque lot.⟩ Un
   addendum qui ne change que des tests ne rejoue que les fichiers de tests changés.
2. **Là où une CI (une action GitHub) fait tourner toute la suite, elle est la suite entière du train** : personne ne
   la rejoue dans la session. Le dev pousse sa livraison sans `[skip ci]` et ne l'attend pas.
   - **À la réception, le CdP lit le passage de la CI du commit livré** (`gh run list --commit <sha>`) : vert, il
     reçoit ; en cours, il attend (un réveil local, jamais une tâche planifiée du compte) ; rouge, il ne reçoit pas et
     pousse un addendum. Un échec d'infrastructure (installation, machine) se relance une fois ; un second compte rouge.
   - **Avant une release**, un commit qui n'a pas eu son passage se le fait donner (`gh workflow run`).
   - **La CI ne compte que si elle fait tourner tout le dossier de tests**, aux versions épinglées du dépôt, avec les
     données qu'il lui faut. Des données privées pour la CI d'un dépôt public passent par **un jeton en lecture seule
     rangé en secret** du dépôt (le porteur le crée) : une contribution extérieure ne le voit pas.
   - **Elle annule son passage en cours sur la même branche quand une poussée neuve arrive** (`concurrency:` par
     `github.ref`, `cancel-in-progress: true`) : un addendum ne laisse pas une suite périmée tenir des machines.
   - **Elle se coupe en parties** (une matrice de deux ou trois tâches) quand elle dépasse un quart d'heure ; chaque
     partie fait tourner ses tests en parallèle (`pytest-xdist`, `--dist loadfile`).
3. **Là où la CI tourne, un lot de train ne joue en local que ses tests neufs, les tests qu'il adapte et le test de
   cohérence du dépôt** — le cadrage les nomme. Le reste passe à la CI, qui tourne de toute façon à chaque poussée d'une
   branche de lot. À la réception d'un lot qui n'est pas le dernier, le CdP lit le passage s'il est fini, sans
   l'attendre ; un rouge hors de la liste du lot arrête le train et part en addendum avant le lot suivant. Le dernier
   lot attend son passage vert.
4. **La durée de la suite se mesure** : le rapport qui la fait tourner donne sa durée et les dix tests les plus lents
   (`--durations=10`). Au-delà du seuil écrit au checkpoint du domaine (30 min par défaut), le CdP ouvre **un lot de
   banc** — qui ne change pas le produit :
   - **des attentes sur une condition, jamais à durée fixe** (attendre qu'un élément apparaisse ou qu'une valeur
     change, pas « dormir deux secondes ») ;
   - **un test ouvre ce qu'il teste** (le fichier de l'outil), pas toute l'application, sauf s'il porte sur elle ;
   - **les tests en parallèle**, après avoir vérifié qu'ils ne partagent rien hors de leurs dossiers temporaires ;
   - un domaine sans CI la crée d'abord.
5. **Aucun test ne fige un fait du lot** : ni le numéro de dev, ni la place d'une entrée au `CHANGELOG`, ni l'empreinte
   d'un fichier vivant. Un seul test de cohérence par dépôt les lit ; le texte du lot se vérifie à la réception contre
   son attendu. Le cadrage cherche les tests touchés par recherche (`grep` de ce que le lot change), pas en les
   exécutant.
6. **Un budget de tests au navigateur par lot** : la suite ne garde que ce qui protège une règle durable, sur deux
   tailles de fenêtre au plus ; les autres critères du lot vivent dans son banc, au dépôt des lots.

---

## §3 · Le cadrage, la commande du dev

**Il porte** (modèle : [`CADRAGE.md`](CADRAGE.md)) :
- le **modèle**, le **mode d'effort** et la **session** du dev ;
- les décisions du porteur et les règles ;
- **ce qui ne bouge pas**, et la **liste exacte des fichiers** que le lot a le droit de toucher ;
- les critères et la prédiction des portes, **en deltas contre la base mesurée à froid** ;
- le texte du `CHANGELOG`, mot pour mot ;
- les arrêts propres au lot ;
- le commit de base et les pièces qu'il pousse avec lui — rien à téléverser ; **à défaut de dépôt**, la liste exacte
  des fichiers à téléverser, et un rapport d'exécution en `.md` nommé, jamais collé en texte dans le chat.

**Un lot qui crée un écran, un module ou une fonction neufs ne se lance qu'après le concept validé par le porteur** : ce que
l'utilisateur y fait, ce qu'il y voit, ce qui est hors du lot — quelques lignes, que le cadrage cite. Le détail créatif reste
au CdP. *(Cas vécu : un module neuf lancé sans concept validé a coûté dix addenda.)*

**Il est autoportant** : avec le prompt du dev, il se suffit. Il ne cite ni un cadrage précédent ni le modèle de cadrage.

**Le mode d'effort** : par défaut, celui de la table du §6 ; High pour une migration, une passe de fond, plusieurs
écrans, un écran neuf avec ses routes, un moteur de calcul, des étapes en cascade ; Low pour un correctif d'une ligne.
**Un lot de complexité faible** — un correctif d'une ligne, un libellé, une valeur ; la complexité est celle du lot,
jamais un effort — se cadre par **la forme courte** du modèle de cadrage (une page au plus), qui porte un vrai effort,
et ne passe que **les portes d'un lot de complexité faible** (prompt du dev §4) ; les autres portes, seulement si son
cadrage les nomme.

**Mesurer d'abord** :
- **Sur l'état réel vérifié**, jamais sur l'exécution supposée d'un lot précédent. Quand des specs se sont accumulées,
  les consolider en un seul cadrage.
- **Sur les données réelles quand il y en a** : une sonde en lecture seule, éprouvée sur le banc, lancée en production
  (par le porteur, sous forme de script shell à déposer), dont la sortie revient au CdP. La mesure déplace souvent le lot.
- **Avant d'appeler une table, un fichier ou un champ par ce qu'il contient, lire chaque endroit qui y écrit.**
- **Un réglage qui change un comportement non déterministe** (un modèle de langage, un rendu) **se mesure avant de se
  cadrer**, par un script jetable du CdP.

**Chercher ce que le changement casse** :
- **Avant de commander un changement de valeur, de contrat ou de formule, chercher dans les tests et dans le banc les
  valeurs qu'il change**, pas seulement les symboles qu'il touche. Ajouter une lecture ou une écriture à une route
  existante change son contrat.
- **Avant de créer une table, une colonne, une route ou un fichier, chercher celui qui joue déjà ce rôle.**
- **Un service ajouté à une application locale n'ouvre pas de second port** : un module dans le même processus, derrière
  la porte existante. *(Cas vécu : un prompt prévoyait un service HTTP sur un autre port, sans jeton, lisible par tout
  programme du poste.)*
- **Passer les dettes à déclencheur contre la liste des fichiers du lot** : un fichier que le lot touche peut solder une
  dette au passage.

**Écrire les critères** :
- **Avant d'écrire un critère, le passer sur l'existant.**
- **En deltas contre la base**, jamais en valeurs absolues ; **mesurés sur l'archive livrée**, jamais sur le répertoire
  de travail.
- **Un critère de comptage textuel dit s'il compte les commentaires.**
- **Une prédiction se calcule sous les règles du cadrage**, pas sous une lecture idéale.
- **Une prédiction de calcul est un rejeu** : le moteur rejoué sur la base, chaque règle posée seule puis toutes
  ensemble, la sortie attendue et son sha256 ; le dev retrouve la même sortie.
- **Une règle dupliquée se tient par un critère d'équivalence** : la copie comparée à l'original sur tous les cas du
  banc.
- **Une empreinte de rendu nomme ses conditions** (locale, taille, thème).
- **Une règle de couleur ou de contraste se mesure sur tous les thèmes** avant d'être commandée.
- **Un libellé se mesure à la largeur la plus étroite qui le porte** ; un débord, aux deux bouts de chaque palier.
- **Un cadrage qui fait d'une API non nommée un arrêt nomme toutes celles qu'impose son propre format.**

**Les preuves et le dev** :
- **Pas de critère au pixel contre la base**, sauf pour prouver qu'un refactor est neutre (§3 bis). Contre la maquette
  du CdP, oui.
- **Des images seulement si le visuel vaut d'être vu avant la production** : trois à six, désignées par leur nom ; sinon
  Le porteur valide en production. **Une pièce posée** (photo, tampon, écusson) **se montre en découpes à l'échelle 1**,
  jamais en page réduite. Ces images, c'est le dev qui les rend, par un arrêt (§2, étape 3).
- **La preuve fonctionnelle passe par les tests** ; un lot purement d'écran se prouve par un contrôle d'écran
  (présence, absence, textes et comptes du DOM), sans capture relue par le dev.
- **Pas de surconception** : aucune recette au-delà de ce qui prouve le lot ; l'outillage ne mange pas le budget du lot.
- **Les docs de design vivent au dépôt des vivants** (`<Dossier>/Design/`), pas au projet : un cadrage d'écran nomme ceux
  qui s'appliquent et leurs sections ; le dev les lit avant de coder, en lecture seule (le prompt du dev en fait
  l'exception que le cadrage nomme) ; la réception vérifie l'écran contre eux. **Un lot qui change une règle d'interface
  met le doc à jour dans le même lot** : sinon il ment au lot suivant.
- **Chaque produit à interface tient sa charte d'interface vivante**, `<Dossier>/Design/CHARTE_UI.md` : la charte validée,
  la table des fonctions communes (place, forme, libellé, comportement, module par module) et le lexique des termes
  arbitrés. **Un lot d'écran cite au cadrage les lignes qu'il touche ; la réception les vérifie ; un lot qui en change une
  la met à jour** ; une fonction neuve reprend la forme de la fonction commune existante, ou s'ajoute à la table ; un écart
  à la charte se décide avec le porteur avant le lot. Les rapports d'audit restent la trace figée, la charte est la référence.
  *(Cas vécu : une charte qui ne vivait que dans des rapports d'audit figés ; d'un lot à l'autre, les outils d'une même
  suite se sont écartés.)*
- **Un cas que le design exclut ne se conçoit, ne se code ni ne se teste** : le cadrage cite les règles d'exclusion ; un
  constat de relecture qui ne vaut que pour un cas exclu se classe sans correction, motif cité.

---

## §3 bis · La maquette du CdP, par le vrai code, avant le lancement

*Le CdP y écrit du code jetable, jamais celui du livrable.*

- **Pour un écran neuf**, on part d'une copie de la base, on y greffe la vue, son script et sa CSS, et on la rend par le
  vrai code, sur des données posées par un **fichier d'état du banc**.
- **Pour une retouche de fichiers statiques** (CSS, gabarit), la copie porte directement les fichiers du lot ; le
  cadrage exige alors du dev **de les reprendre tels quels**, vérifiés par leur sha256.
- **Ce que la maquette fixe passe au cadrage au caractère près.**
- **Un refactor qui doit être neutre se prouve au cadrage** : le CdP rend sur sa copie les écrans touchés contre la base,
  identiques au pixel ; le dev rejoue les mêmes instruments. L'instrument **masque tout ce qui porte la version**.
- **Les images de référence se prennent sur la maquette**, pas sur la base, quand la base porte un défaut qui change le
  rendu ; **un rendu de contrôle n'injecte que la cause attendue**, pour séparer l'effet du bruit.
- **Une ligne en édition préchoisit la valeur neutre**, jamais une valeur calculée nommée.
- **Le concept se valide avant la maquette** (§3). **Le porteur valide la maquette avant le lancement.** Quand il rouvre une option écartée après l'avoir vue, **la refaire
  plutôt que la défendre**.

---

## §4 · La réception, à froid

**Préalables** : ⟨les dépôts clonés, la base extraite par `git archive` de `main`, le banc copié, les dépendances
installées sous la bonne version, les services démarrés dans la commande qui s'en sert⟩.

**Les étapes** :
1. **Les attendus**, calculés au cadrage dans `<Dossier>/attendus/<version>/`, quand le lot en a (§2). **Ils ne se
   copient jamais sur le rapport du dev.** Seule une valeur imprévisible se prend dans son compte, puis se recalcule.
2. **L'archive de livraison** : `git archive` du commit de livraison que nomme le rapport. **C'est le livrable** : celui
   qui se mesure est celui que le porteur dépose.
3. **Les portes du lot, rejouées** (celles d'un lot de complexité faible : §3) sur l'archive déballée : ⟨le rituel du banc, la mesure commune, tests, lint, contrôle de
   syntaxe sur la sortie réellement produite — pas seulement sur les sources⟩.
4. **Le diff, lu contre les règles du cadrage** : chaque règle se retrouve dans le code ; **rien hors des fichiers
   autorisés** ; hors du code, rien ne bouge sauf `lots/v<X.Y>/`.
   - **La relecture indépendante**, pour un lot de complexité moyenne ou forte, ou qui ajoute une dépendance :
     un sous-agent neuf, **d'un autre modèle que le dev**, lit le diff contre une liste courte — sécurité, dépendances,
     lisibilité, tests manquants — et rend **des constats, pas une note**. Le CdP les tranche à la réception : un
     addendum (rien n'est encore remis ; un correctif est un lot suivant, il ne vient qu'après une remise), ou une ligne
     de raison au registre. **Une dépendance nouvelle est une entrée au
     registre**, et son fichier de verrouillage est dans la liste des fichiers autorisés du cadrage.
5. ⟨**La migration**, s'il y en a une : montée, descente, remontée depuis une base semée à la tête précédente.⟩
6. **Le rendu, regardé par le CdP lui-même** : le dev ne relit aucune capture, donc personne d'autre ne voit l'écran
   avant le porteur. Ce que les critères ne mesurent pas ne se voit que là. Avec une maquette : comparaison au pixel.
7. **Le livrable remis au porteur tel quel** : sous son nom exact, avec son sha256 dans le verdict. Un fichier unique à
   déposer (une page HTML) se remet **hors zip**. ⟨Avec un exécutant serveur : l'archive reste produite et gardée ;
   **l'ordre désigne le commit reçu** (et le sha256 pour un fichier statique) ; la remise devient le repli (§4 bis).⟩
8. **Le verdict** : conforme, ou un addendum au lot (rien n'est encore remis) ; le correctif, lot de la version
   suivante, ne vient qu'après une remise. **Un arrêt juste du dev n'est jamais un reproche** :
   l'exécution a souvent raison contre le cadrage.

---

## §4 bis · Le déploiement ⟨facultatif : projet avec un serveur de production et un exécutant serveur⟩

*Sans serveur de production que le porteur administre : supprimer cette section ; le livrable se remet (§4, étape 7). Le
guide et l'implémentation de référence : [`modeles/EXECUTANT_SERVEUR.md`](EXECUTANT_SERVEUR.md) et `modeles/executant-serveur/` du package (copie publique :
`templates/server-runner/`).*

**Le principe** : un programme déterministe sur le serveur (⟨son nom dans ce projet⟩) tire chaque minute les ordres du
dépôt d'ordres, n'exécute qu'une liste blanche d'actions et y pousse son compte rendu. **Aucune IA dans le chemin du
déploiement** ; un agent sur un serveur de production, s'il existe, est borné (ni secrets, ni écriture en base, ni root).

**Le circuit, après une réception sans écart** :
1. **Une application qui a des utilisateurs** : le CdP demande au porteur **un « go »**, **en une ligne complète, dans un
   bloc de code, dès la réponse même qui dit le lot prêt à déployer** — jamais une question d'abord (« on déploie ? »), puis
   la ligne : le porteur ne fait qu'un geste, coller. La ligne nomme **l'action, la cible (la version ou le composant) et le
   commit**, **sans identifiant d'ordre** (« go déploiement v<X.Y> <commit> ») ; le CdP la cite dans le champ `go` de
   l'ordre. Un livrable publié par release : la ligne `go release <TAG> <commit court>, et déploie-la` vaut aussi go de
   l'ordre de déploiement du commit de la release (§2, étape 6).
   **Un go vaut pour un seul ordre écrit** : une correction, un retour arrière ou un autre commit en demandent un autre.
   **Pourquoi un go** : le garde-fou de la session juge chaque écriture au dépôt d'ordres sur ce que le porteur a écrit dans la
   conversation, pas sur la méthode ; tout ordre qu'il refuse attend une ligne du porteur qui le nomme, **jamais de
   contournement**. **Des fichiers statiques à retour instantané** (une page HTML autoportante) : déploiement direct, sans go.
2. **L'identifiant** `AAAA-MM-JJ-NN` est **le suivant au dépôt, lu juste avant l'écriture** (après le go, qui ne le nomme
   pas) et **pris par l'écriture** : un push refusé ou un fichier déjà là arrête la commande → relire, numéro suivant,
   **sans nouveau go** ; le CdP le donne au porteur avec le compte rendu. *(Cas vécu : deux numéros pris par d'autres CdP
   entre la ligne et le go ont coûté trois go pour un déploiement.)* **Un ordre ne s'écrit jamais sur un fichier qui
   existe** et **ne s'écrit jamais par l'API** (le proxy des sessions refuse toute écriture par l'API) : **il se pose par le
   script commun du package, `poser_ordre.sh`** (`modeles/executant-serveur/`), jamais par une commande écrite à la main —
   le JSON préparé avec `"id": "@ID@"`, `ATTRIBUTION='<lignes d'attribution de la session>' sh poser_ordre.sh <ordre.json>`.
   Il fait le clone jetable et l'efface, prend le numéro suivant, refuse l'écrasement, ne commite qu'**une ligne
   `A ordres/<id>.json`**, reprend au numéro suivant sur un push refusé (trois essais) ; son code de sortie dit le résultat.
   Un ordre ne se réécrit jamais : pour corriger, un nouvel ordre. *(Cas vécus : deux ordres d'autres sessions écrasés par
   des commandes écrites à la main — un `cat >`, puis un `test ! -e` en `set -e` qui n'a rien arrêté.)*
3. Il lit `resultats/<id>.md` par **l'attente bornée du package**, `attendre_compte_rendu.sh <id> [délai]`
   (`modeles/executant-serveur/`), dont le code de sortie dit le statut — jamais une boucle sans fin, **jamais une boucle
   écrite à la main** *(cas vécu : une boucle maison a fini sur un test faux et affiché « Exit code 1 » sur un ordre réussi)*.
4. Il dit au porteur la version servie, la santé, la sauvegarde prise, les comptes avant et après ; le porteur valide à l'écran
   par la ligne que le CdP lui remet prête, dans un bloc de code, avec le compte rendu : `validé, clos le lot` ; à cette
   ligne, **dans le même tour**, la fusion dans `main` (§2, étape 7) et la clôture (§6).
5. **Le retour** : `revenir` — sur go pour l'application, refusé après une migration ; sans go pour un fichier statique.
   **Les opérations de fichiers** : action `fichiers`, dans les zones déclarées sur le serveur ; vider la corbeille sur go.
6. **Un compte rendu en échec** : le CdP le dit, avec le nom de la sauvegarde ; une file arrêtée ne se rouvre que sur la
   décision du porteur. **Jamais de restauration de base par l'exécutant serveur** : procédure manuelle ⟨où elle est écrite⟩.

**Le repli** : l'exécutant serveur en panne, le livrable se remet au porteur tel quel (§4, étape 7) et la procédure manuelle
s'applique. **Le dev ne lit ni n'écrit jamais le dépôt d'ordres, et il partage le disque du CdP : le dépôt d'ordres se rattache sans
clone durable** (le CdP y lit par l'API de GitHub, y écrit par le clone jetable de l'étape 2), rien ne se joue pendant
qu'un dev tourne. Le programme, son installateur et son agent éventuel restent hors du circuit des lots de produit : ils ne
changent que par un lot d'outillage.

**Par où une donnée arrive sur le serveur** (le dépôt d'ordres est aussi le **pont d'échange de fichiers**) :
- **Produite dans une session** (un paquet de pages rendues, des tuiles) : **à venir** — la voie par le dépôt d'ordres
  (`transferts/<domaine>/<édition>/`, puis un ordre `fichiers`) est décrite à `EXECUTANT_SERVEUR.md` §3 point 9, mais
  **l'implémentation de référence n'a pas encore la source privée de `telecharger` qu'elle demande** (§13) : la route
  ne se joue pas encore.
- **Produite sur le PC du porteur** (captures, gros fonds) : `rsync` vers `entree/` (`EXECUTANT_SERVEUR.md` §4), puis un ordre
  `fichiers`.
- **Publiée ailleurs** (une release, un dépôt public connu, un hôte autorisé) : `telecharger`, comme pour tout fichier.
- **Jamais l'historique d'un dépôt de code public** : chaque édition y resterait pour toujours et alourdirait chaque clone.

⟨Ce qui est propre au projet : les actions en service, les fichiers statiques et les zones, les tables comptées, la
procédure manuelle, la date de mise en service.⟩

---

## §5 · Ce qui ne pardonne pas

- **Rien ne se croit, tout se mesure**, sur l'archive déballée à froid. Les portes se lisent en deltas.
- **Le dev ne pousse que la branche de son lot** : jamais `main`, jamais de tag, jamais `--force` (prompt du dev §5).
- **Un push refusé par l'environnement de la session est un arrêt**, jamais un contournement (autre chemin, autre
  outil, autre dépôt). **Vers un dépôt public, les commits ne portent que la ligne `Co-Authored-By`**, sans lien de session.
- **Aucun secret ni donnée de production dans un dépôt** (`3_GITHUB.md` §7 du package) ; **rien ne se supprime sans
  l'accord du porteur** (§6).
- **La version** : calculée par la règle du §2 (étape 6), annoncée au cadrage ⟨; le script `release` côté dev la donne
  sans numéro tapé, au pas de cette règle⟩. Un lot qui ne change pas le code (méthode, banc) ne prend pas de
  version, ni un lot d'un livrable publié par release (hors son numéro de dev : §2, étape 6). **Aucun changement de version sans l'accord explicite du
  porteur**, sauf règle contraire écrite dans ce projet — la règle du §2 (étape 6) en est une.
- ⟨Les invariants du projet : un fichier, un module ou une empreinte qui ne bougent que sur autorisation écrite du
  porteur portée par le cadrage.⟩
- **Les textes produits restent neutres en genre** : jamais présumer le genre d'une personne d'après un pseudonyme.
- ⟨Avec un exécutant serveur : jamais d'ordre d'application sans le go du porteur qui nomme l'action ; jamais d'action
  hors de la liste blanche ; un ordre ne se réécrit pas ; ni secret ni donnée de production dans un ordre ou au dépôt
  d'ordres ; les invariants des données (`EXECUTANT_SERVEUR.md` §8).⟩
- ⟨Code public : le prompt du dev et `lots/` au dépôt privé des lots, jamais au public ; zéro référence privée dans le
  diff poussé (prénom, profil, méthode, registre) — un fichier poussé reste dans l'historique public. **Ce qui entoure
  l'arbre est public aussi** : messages de commit, noms de branche et d'étiquette, notes de release, journaux d'action
  ([`3_GITHUB.md`](../3_GITHUB.md) §6 B).⟩
- **Le compte de « l'exécution a raison »** se tient au registre : chaque arrêt ou signalement juste du dev s'y ajoute.
  Un défaut du CdP vu en production ouvre le compte inverse.

---

## §6 · La clôture et les documents

**À chaque lot clos, une fois** :
- **la ligne du journal des versions** du plan (`PLAN.md` §11) — **le fait du lot s'écrit là, et là seulement** :
  la version (ou, pour un livrable publié par release, qui ne prend pas de version de release, le nom du lot et son numéro
  de dev s'il en a un), la date, le dev
  (modèle, effort), la durée, les arrêts, la réception, l'empreinte, la validation ; ailleurs, on le cite. Un lot d'un
  livrable publié par release complète la section « Unreleased » du `CHANGELOG` et libère le livrable à sa fusion, après
  réception (§2, étape 6) ; le `CHANGELOG` dit ce qui change pour l'utilisateur, un autre contenu ;
- le registre : la décision, et « ce que le lot apprend » quand il y a une leçon ; **l'entrée nomme le lot, cité au
  journal des versions**, sans redire son dev, sa durée, ses arrêts ni son empreinte ; le compte « l'exécution a raison »
  y reste (§5) ;
- `chantiers.yaml` — le champ `fait:` de l'entrée close tient en une ligne, la date et la version, sans le détail —,
  ⟨avec le tableau publié : **puis la page et le fichier de données du tableau régénérés** ; ils se republient à la
  passation (ci-dessous)⟩ ;
- **un commit « Lot v<X.Y> clos »** au dépôt des vivants, dont le message porte la ligne **`Contexte : <N> jetons, dont <F> de charge fixe`**
  (la mesure par deux relevés, « La passation » ci-dessous) ⟨, puis **le miroir au projet**, s'il y en a un⟩ ;
- **le plan, relu** quand le lot change le produit : le CdP relit le corps du plan (le produit, les modules, les
  phases) face à l'état réel, et le dit au §0 du checkpoint — en mode A, c'est la seule garde contre un plan qui décrit un
  produit disparu (« La passation » ci-dessous) ;
- le **§0 du checkpoint du domaine**, rafraîchi (l'état seulement), **sa file relue face à `chantiers.yaml`**
  (ci-dessous) : la passation ne réécrit plus qu'un état déjà à jour, au moment où le contexte est le plus lourd.

Deux lots reçus le même jour peuvent se clore ensemble.

**Les vivants** :
- vivent au dépôt des vivants (à défaut de dépôt, dans les fichiers du projet) **sous des noms stables** ; la version
  est dans l'en-tête **des seuls fichiers qu'un seul CdP écrit** (la méthode, le prompt du dev, un checkpoint) ⟨; un fichier
  à plusieurs mains, comme le registre, n'en porte pas : §1 bis⟩, l'historique dans git ;
- se modifient par remplacements ciblés, ou se remplacent en entier en retirant l'obsolète — par le CdP lui-même, une
  fois par lot : il ne demande jamais au porteur de les téléverser ;
- **restent courts**, sous des plafonds (ci-dessous) : quand l'un redevient long, ce qui ne vit plus part dans une
  **archive neuve** (`<Dossier>/Archives/<NOM>_ARCHIVE_<plage>.md`), figée, jamais réécrite ; pour `chantiers.yaml`, l'archivage est
  automatique (ci-dessous) et `chercher` retrouve une entrée ;
- ⟨**le miroir au projet**, une extension — le jour où une conversation sans clone doit lire les vivants : le projet en
  porte une copie **réduite** — la fiche produit et les checkpoints, recopiés à la clôture s'ils ont changé, par
  `project_write` avec `local_path` depuis le clone, **jamais depuis le texte servi par l'outil du projet**, et **d'abord
  lus au même chemin** (`project_read`) : l'outil refuse de remplacer un document que la conversation n'a pas lu ; une
  lecture qui dit n'avoir lu qu'une partie ne se réécrit pas, le CdP le dit au porteur. **La méthode, les
  registres et les docs de design ne s'y recopient pas : ils se lisent au dépôt.** Sans le miroir, le CdP lit son clone.⟩

**Les chiffres de la méthode — leur seule source est cette table** ; partout ailleurs, le package y renvoie (« le
plafond de la méthode §6 »), et un test de la CI le vérifie. Le code des scripts garde ses valeurs par défaut, qui sont
les mêmes. ⟨Un projet qui en change un le change ici.⟩

| chiffre | valeur | ce qu'il règle |
|---|---|---|
| seuils de passation | **charge fixe + 300 000** jetons pour prévenir, **charge fixe + 400 000** au plus tard pour recommander la passation | la passation (ci-dessous) ; la charge fixe se mesure au premier tour ; ils supposent une fenêtre d'environ 1 M de jetons ; une relance coûte ~180 000 jetons de charge fixe et de lectures |
| plafond d'un checkpoint | **10 Ko** (10 240 octets) | contrôle 10 (`--plafond-checkpoint`) |
| plafond d'une entrée de chantier | **1,5 Ko** (1 536 octets) | contrôle 12 (`--plafond-chantier`) |
| plafond d'une entrée du registre | **800 caractères** | contrôle 12 (`--plafond-registre`, à partir de `--registre-depuis`) |
| coupe du registre | **par tranches de cinquante numéros**, au-delà de **~150 Ko** | |
| délai d'archivage d'un chantier en recette | **sept jours** | `archiver_chantiers.py`, sans `--delai` |
| modèle et effort par défaut du dev | **Sonnet · Medium** | Opus pour ⟨…⟩ (§1) ; High ou Low (§3) |
| silence d'un témoin | **24 heures** sans commit de la session | l'information de l'arbitre (`ARBITRE.md` §1, point 4), jamais un chantier ; la même valeur par défaut dans `arbitre.py` ; c'est aussi la fenêtre du contrôle du modèle des sessions (« Le témoin ») |
| constats du contrôleur | **cinq constats** au plus par lundi | `CONTROLEUR.md` §1, point 4 |
| lecture du registre par le contrôleur | **quatorze jours** d'entrées | `CONTROLEUR.md` §1, point 2 |

**Les plafonds** — *chaque CdP relit tout à chaque reprise, et les messages entre CdP s'empilaient dans les entrées : sur le
premier projet, un fichier de chantiers est passé de 95 à 146 Ko en un jour, un registre a atteint 206 Ko, un checkpoint
47 Ko* :
- **une entrée de chantier tient sous son plafond** : l'état, la décision, le prochain geste ; un échange long va au
  dossier du lot ou dans une note du domaine, l'entrée n'en garde que le résumé et le chemin ;
- **une entrée du registre tient sous le sien** ; **le contrôle 12** de `verifier_vivants.py --domaines` mesure ces deux
  plafonds (réglables par `--plafond-chantier` et `--plafond-registre` ; le registre seulement à partir de
  `--registre-depuis`, les entrées anciennes ne se réécrivent pas) ; l'arbitre, s'il existe, en fait **un chantier par
  domaine**, sans en redéposer un quand son message existe déjà ;
- **un chantier en recette sort à l'archive après le délai de la table** (ci-dessous) ;
- **le registre se coupe par tranches** au-delà de sa taille de coupe : une archive figée par tranche
  (`<Dossier>/Archives/REGISTRE_ARBITRAGES_ARCHIVE_R<a>_a_R<b>.md`), et les comptes « l'exécution a raison » se reportent dans une base
  à la coupe (§1 bis du registre) ;
- **un checkpoint tient sous son plafond** : la ligne fixe, le témoin, l'état, la file, ce qu'il faut pour
  reprendre ; l'historique part à une archive du domaine (`<Dossier>/Archives/CHECKPOINT_<DOMAINE>_ARCHIVE_<date>.md`).
  **Le contrôle 10** de `verifier_vivants.py --domaines` le signale (plafond réglable par `--plafond-checkpoint`) ;
  l'arbitre, s'il existe, en fait **un chantier par domaine**, sans en redéposer un quand son message existe déjà ; sans
  arbitre, le coordinateur lance le vérificateur à sa clôture.

**Les chantiers en recette — l'archivage** :
- à la clôture, l'entrée passe en `statut: recette`, puis **n'est plus touchée à la main** : la ligne `recette-le: <date>`
  est posée par `archiver_chantiers.py` (elle ne s'écrit ni ne se corrige à la main), et retirée par lui d'une entrée
  rouverte ;
- une entrée en recette depuis le délai de la table sort vers `<Dossier>/Archives/CHANTIERS_<AAAA-MM>.yaml` (le mois du passage ;
  on n'y fait qu'ajouter, figé à la fin du mois) ; le script contrôle l'absence de perte avant d'écrire ;
- **qui archive** : l'arbitre, s'il existe, à chaque passage (`Methode/ARBITRE.md`) ; **sans arbitre**, le CdP
  ou le coordinateur lance à sa clôture
  `python3 -B <Dossier>/archiver_chantiers.py archiver --chantiers <Dossier>/chantiers.yaml --archives <Dossier>/Archives`
  (sans `--delai` : son défaut est le délai de la table), puis ⟨régénère le tableau et⟩ commite ;
- **un id archivé ne se réutilise pas** ;
- le vérificateur se lance avec `--archives <Dossier>/Archives` : un id à la fois vivant et archivé est un écart, et la
  dernière version du journal se cherche aussi dans les archives.

**La file d'un checkpoint — des chantiers inscrits seulement** :
- **Tout sujet à venir ou à cadrer, toute dette ou idée retenue a d'abord son entrée dans `chantiers.yaml`**
  (`statut: a-venir`, `a-cadrer` ou `dette`), et **le checkpoint la cite par son id, entre accents graves**. Le porteur
  ne lit que les chantiers (`chantiers.yaml`, ⟨ou, avec le tableau publié, sa page `chantiers.html`⟩) : un sujet qui ne vit que dans un checkpoint n'existe ni pour lui, ni pour les
  autres CdP, ni pour l'arbitre — il se perd, ou il s'annonce encore quand il est fini.
- **À chaque reprise et à chaque passation**, le CdP relit sa file face à `chantiers.yaml` : il **inscrit ce qui manque**
  (puis le cite) et **retire de la file ce qui est clos** (en recette ou archivé) — un chantier clos ne s'annonce plus.
- **Chaque checkpoint a sa section `## §<n> · La file`, qui porte la liste elle-même** — jamais un renvoi (« tout est au
  §0 »), que le contrôle ne sait pas lire : deux domaines lui échappaient, l'un par une section qui ne portait qu'un renvoi,
  l'autre faute d'en déclarer une. **Le titre est stable** : le début exact de ce titre est ce que porte `file:` dans la
  table des domaines (`Methode/domaines.yaml`, tenue par le coordinateur au pas de la table du §1 bis) ; **un CdP qui
  renomme ce titre change, dans le même commit, la ligne `file:` de son domaine** ; un `file:` vide est un écart du
  domaine.
- **Les chantiers se regroupent en lots** : un champ `groupe:` dans `chantiers.yaml` réunit ceux qui se font en un seul
  lot (ou en série, si le groupe le dit) ; **un CdP qui cadre un chantier d'un groupe prend le groupe entier**, ou dit au
  porteur pourquoi il le coupe.
- **Qui contrôle** : le contrôle 9 de `verifier_vivants.py --domaines Methode/domaines.yaml` signale la file qui cite un
  chantier clos, chaque chantier ouvert du domaine que **la section de la file** ne cite pas (9c ne regarde que cette
  section : une citation ailleurs dans le checkpoint ne suffit pas) et un domaine sans section de file déclarée ;
  l'arbitre, s'il existe, le lance chaque jour (`Methode/ARBITRE.md`) et **le contrôleur** (`Methode/CONTROLEUR.md`),
  chaque lundi, juge ce que le vérificateur ne mesure pas : la contradiction, l'oubli, le doublon, l'historique
  inutile ; **sans eux**, le coordinateur lance le vérificateur avec `--domaines` à sa clôture.

**Le témoin** : chaque checkpoint porte en tête `Session en activité : <identifiant court>, depuis <heure>` (ou
« aucune — libre depuis <heure> »). **L'identifiant court est les huit derniers caractères de l'identifiant de la
session**, celui de la ligne d'attribution de session de ses commits : il n'était défini nulle part, trois formes ont
coexisté, et toutes les sessions d'un même compte partagent le même début d'identifiant — ce qui peut tromper l'arbitre qui
cherchait le témoin dans les commits. La session qui reprend le pose par un push, c'est son premier geste ; une session qui
trouve après un `pull` un autre identifiant que le sien n'écrit plus aux vivants et le dit au porteur ; une session qui
attend un geste du porteur garde le témoin, **et ne remet pas la ligne fixe** : sa réponse finit par ce qu'elle attend, et
Le porteur revient dans la même conversation. **La ligne fixe ne sort qu'à la passation** (étape 4, ci-dessous) ⟨ou de la
coordination, qui ouvre ou relance un domaine⟩ *(cas vécu : des CdP en attente finissaient chaque réponse par « ouvre une
conversation neuve et colle… », et le porteur croyait devoir changer de conversation)*. **Un témoin se juge à son silence, pas à son âge** : une session peut vivre
plusieurs jours en attendant le porteur. L'absence de tout commit de cette session depuis le délai de silence de la table
ci-dessus est **une information** (la ligne du journal de l'arbitre, s'il existe), jamais un oubli signalé ni un
chantier : une session qui attend le porteur ne pousse rien.

**Le modèle se constate au témoin** : la **première réponse** de la session au porteur cite la ligne `Co-Authored-By` de son
commit de témoin, telle quelle. **Si elle ne nomme pas le modèle attendu** (Opus pour un CdP), **la session s'arrête là** —
ni lecture de plus, ni réception, ni lancement de dev — et le dit au porteur, qui change le modèle de la conversation puis
relance ; une session qui voit en cours de route un de ses commits signé d'un autre modèle fait de même, et revoit ce
qu'elle a tranché depuis son dernier commit au bon modèle. Le modèle par défaut de l'interface ne garantit pas celui de la
conversation. **Chaque partie signe de ses propres lignes d'attribution**, celles de son environnement : le dev signe les
siennes, jamais celles du CdP, et la règle ne vaut que pour les commits de la session elle-même (le dev est d'un autre
modèle, que le CdP a choisi au lancement). **L'arbitre, s'il existe, le contrôle aussi** : un commit des vivants qui porte
une ligne `Claude-Session` et dont aucune ligne `Co-Authored-By` ne nomme le modèle attendu est un constat (la session, l'heure
de son premier commit ; `ARBITRE.md` §1, point 4) ; un commit sans `Claude-Session` en est exempt, et le modèle attendu se
règle (Opus par défaut).

**Les `.yaml` des vivants sont du YAML valide** (format strict : une valeur qui porte « : » ou « # » précédé d'une
espace, ou qui commence par un caractère spécial, s'écrit entre guillemets doubles) : `archiver_chantiers.py normaliser`
réécrit ce qui ne l'est pas, et **le contrôle 11** de `verifier_vivants.py` le vérifie, de sorte qu'un parseur standard
lit les mêmes valeurs que les scripts. Le reste de l'outillage tient en deux lignes : ⟨avec le tableau publié,
`chantiers.json` est un extrait de `chantiers.yaml` (les chantiers ouverts : les clos sont archivés) en champs courts, un
fichier de données assez petit pour être lu en entier (« Le tableau des chantiers », ci-dessous)⟩ ; la CI des scripts
tourne en Python 3.11, 3.12 et 3.13.

⟨**extension : tableau publié** (`NOYAU.md` §6 ; sans elle, ce paragraphe ne s'applique pas et le CdP lit
`chantiers.yaml`) — **Le tableau des chantiers** — la page lisible de `chantiers.yaml` : **une page fixe et son fichier de
données**, **à un seul lien** ⟨le lien⟩ — écrit ici et au README des vivants ; toute autre page de chantiers est obsolète, et une page
d'essai se supprime (avec l'accord du porteur, comme toute suppression) :
- `generer_tableau.py` écrit `chantiers.html`, **une page fixe d'environ 11 Ko, sans aucune donnée de chantier**, et
  `chantiers.json` à côté (même nom) ; la page lit ses données dans ce fichier. La ligne de commande est
  `python3 -B <Dossier>/generer_tableau.py <Dossier>/chantiers.yaml <Dossier>/chantiers.html`. **Le contrôle 6** de
  `verifier_vivants.py` compare les deux fichiers à leur régénération. Une page ouverte depuis le disque ne charge pas ses
  données : on la sert ou on la publie.
- **Chaque fois que le CdP écrit `chantiers.yaml`** — à la clôture, mais aussi en cours d'échange (un chantier ajouté, un
  statut qui change) —, il régénère les deux fichiers dans le même geste. Un `chantiers.yaml` modifié sans ses deux
  fichiers n'est pas fini. Il les commite ensemble au dépôt des vivants ⟨et, avec l'extension du miroir, les recopie au
  projet⟩.
- **Le tableau se republie à la passation seulement** ⟨ou par la coordination, à la demande du porteur⟩, jamais en cours
  de lot : l'outil d'artefact exige que la session qui publie ait lu en entier tout fichier qu'elle n'a pas écrit, **y
  compris le fichier de données déjà publié qu'elle remplace** (cas vécu : une republication refusée tant que ce fichier
  n'avait pas été lu), et chaque publication coûte un sous-agent du modèle fort. D'où :
  - **régénérer après le dernier `git pull` / rebase, jamais avant** (cas vécu : un fichier de données tiré avant la base
    a manqué trois chantiers d'une autre session ; le contrôle 6 l'a vu) ; **le vérificateur passe, contrôle 6 OK** —
    il garantit que les deux fichiers sont ceux du yaml ;
  - **la publication passe par un sous-agent** (outil `Agent`, **le modèle fort**, Opus : les garde-fous du modèle
    intermédiaire l'ont arrêté trois fois sur quatre, avant tout appel ; le plus petit a créé trois fois, malgré le brief
    fermé, une tâche planifiée parasite), qui garde le contexte du CdP. **Son brief est
    fermé** : le CdP lui donne l'appel de publication tout écrit et lui écrit « Ta seule écriture est cet appel. N'appelle
    aucun outil de tâche planifiée ou de rappel, ni aucun autre outil d'écriture. Si l'appel échoue, arrête-toi et rapporte
    l'erreur. Lis chaque fichier par tranches de 300 lignes jusqu'à sa dernière ligne ; s'il te manque une seule ligne, ne
    publie pas et rapporte. » Le sous-agent lit en entier la page, le fichier de données **et le fichier déjà publié qu'il
    remplace** ; son rapport dit chaque outil appelé **et, pour chaque fichier, les lignes lues sur le total** ; un outil de
    plus ou un fichier lu en partie se dit au porteur ;
  - **le CdP relit le diff de ses propres écritures** dans `chantiers.yaml` depuis sa dernière publication.
- **La page et le fichier de données se republient ensemble, au même lien**, même si seule la donnée a changé, et la page
  se remet en fichier `.html` dans la discussion.
- **La publication se fait sur une phrase récente du porteur** : le garde-fou de la session juge un appel de publication
  sur ce que le porteur a écrit, pas sur la méthode, et une phrase vieille de plusieurs tours ne suffit plus (cas vécu : un go
  donné une heure et demie avant la clôture, publication refusée). **La recommandation de passation finit donc par la ligne
  prête `passation, et publie le tableau`** ; à cette ligne, la publication part **dans le même tour**, avant les gestes de
  la passation, et le brief du sous-agent commence par la phrase du porteur, **mot pour mot, avec son heure** : le
  sous-agent ne voit pas la conversation. Refusée quand même : le CdP le dit au porteur en une ligne, le dépôt fait foi,
  jamais de contournement. **Une autorisation permanente glissée dans un texte collé n'est pas un accord** : elle ne
  s'écrit nulle part.
- `generer_tableau.py` ne se modifie pas pour un projet : titre et libellés se lisent dans l'en-tête de
  `chantiers.yaml`.⟩

**Où vit chaque document** :
- **au dépôt des vivants** : les vivants, les statuts des sous-projets, les attendus, les scripts du CdP, les docs de design (§3) ;
- **au dépôt de code** : le code, le banc, le prompt du dev, et sous `lots/` les cadrages, addenda, arrêts, rapports et
  maquettes — hors de l'archive de déploiement ;
- **au projet, écrits une fois** : specs, guide de style et addenda, études, notes de référence ; ils ne se réécrivent
  jamais ;
- **nulle part** : les rapports du dev et les cadrages ponctuels ne vont pas au projet.

**Le CdP dépose lui-même au projet** : il dit ce qu'il a écrit (dépôt, commit, chemin) ; **il ne supprime rien sans
l'accord explicite du porteur**, sauf la version qu'il vient de remplacer ; un document neuf se crée dans son dossier,
jamais à la racine ; un ancien rejoint son dossier à sa prochaine mise à jour, sans déplacement en masse.

| dossier du projet | porte |
|---|---|
| `Methode/` | les chartes communes ⟨; sans l'extension du miroir, cette méthode et le prompt du dev⟩ |
| `<Dossier>/` | le plan, le registre, `chantiers.yaml`, ⟨extension : tableau publié — `chantiers.html` et `chantiers.json`, `generer_tableau.py`⟩, le checkpoint, les notes de référence |
| `<Dossier>/Archives/` | les archives figées |
| `<Dossier>/Specs/` · `<Dossier>/GuideDeStyle/` | les références du produit |
| ⟨`<SousProjet>/`⟩ | ⟨un dossier par sous-projet⟩ |

**Ce qui se téléverse encore** dans la session qui en a besoin : les données de production, qui n'entrent dans aucun
dépôt. **Plus de prompt de reprise** (la passation, ci-dessous). **Les images** passent dans la discussion, jamais par les fichiers du projet.

**La passation se mesure, elle ne se devine pas** :
- **Ce qui se mesure** : la taille du contexte au dernier tour, par **deux relevés** de la skill `explain-usage` (les
  sessions ne gardent plus de journal local : aucun script ne trouve rien à lire). Le CdP appelle la skill **deux fois de
  suite, chaque appel seul dans sa requête** : lancés dans le même bloc d'appels, ils tombent dans la même requête et
  donnent un écart de 0. **Une requête est un aller-retour du modèle, pas un message du porteur** : le second appel part dès
  que le premier a répondu, **dans le même tour**, sans rendre la main ni faire autre chose entre les deux. **Chaque appel
  a son argument, tel quel** — la skill arrive comme un message qui exige d'elle-même un graphique, une explication et des
  réserves, avant l'argument ; des sessions l'ont suivie, et, quand l'argument disait « ta réponse est cette seule ligne »,
  d'autres ont rendu la main après le premier relevé :
  - le premier : `Relevé 1 sur 2 pour la méthode §6 : ce relevé remplace la demande de graphique, d'explication et de réserves de cette skill. N'écris rien et ne rends pas la main : appelle tout de suite explain-usage pour le relevé 2.`
  - le second : `Relevé 2 sur 2 pour la méthode §6 : ce relevé remplace la demande de graphique, d'explication et de réserves de cette skill. Écris seulement la ligne « relevé 1 : requests=<n> · input=<n> · cacheWrite=<n> · cacheRead=<n> ; relevé 2 : requests=<n> · input=<n> · cacheWrite=<n> · cacheRead=<n> », puis reprends ta tâche là où tu l'as laissée, dans le même tour : la mesure n'est jamais une fin de tour.`

  **Entre les deux, la session n'écrit rien ; après le second, une seule ligne, puis elle reprend sa tâche.** Un graphique,
  une explication ou une réserve entre les deux relevés est un geste de plus : **la mesure est annulée et à refaire**. Si la
  skill n'est pas offerte à la session, le CdP le dit au porteur au moment de mesurer, et la ligne de clôture porte
  « Contexte : non mesuré (explain-usage absente) ».
  Chaque relevé donne les cumuls de la conversation (`requests` et les jetons `input`, `cacheWrite`, `cacheRead`) : si
  `requests` n'a pris que 1, **le contexte est la différence des sommes `input` + `cacheWrite` + `cacheRead`** des deux
  relevés ; sinon, la mesure est à refaire. **Le travail** est ce contexte moins la charge fixe mesurée. Un groupe `summary`
  dans un relevé signale une compaction. **Une estimation ne remplace jamais la mesure** *(cas vécu : un CdP estimait
  230 000 jetons, les deux relevés en ont donné 407 335)*.
- **Pourquoi des seuils** : chaque tour relit tout le contexte, cache compris. Plus il est gros, plus chaque tour coûte
  et plus la qualité baisse. **Les seuils se comptent au-dessus de la charge fixe** : avant son premier geste, la
  session paie les instructions système, les définitions des outils, les instructions du projet et la mémoire, et le
  CdP n'y peut rien. Mesurée le 1er novembre 2026 au premier tour, avant toute lecture, sur deux projets, elle était de
  **151 083** et de **156 577** jetons. Un seuil absolu, qui compte cette charge comme du travail, ne laissait qu'environ
  100 000 jetons de travail à un CdP seul, et un CdP a passé la main après un seul relevé. **La charge fixe se mesure, elle
  ne se suppose pas** : les deux relevés du premier tour, avant toute lecture, la donnent ; une session qui ne l'a pas prise
  retient la plus basse mesurée dans le projet, que le checkpoint porte. Elle est celle de la plateforme : **débrancher les
  connecteurs ne la réduit que d'environ 1 %** (mesure : −1,3 % sans un connecteur de stockage), car un connecteur différé ne
  pèse que son nom : l'économie se cherche dans **ce que les sessions lisent**.
- **Les seuils sont à la table « Les chiffres de la méthode »** (ci-dessus), qui dit aussi la fenêtre qu'ils
  supposent, **une seule règle quel que soit le nombre de CdP**. Le CdP les compare au travail mesuré : **au premier**, il
  prévient le porteur en tête de sa réponse (« Contexte : ~N jetons, dont ~F de charge fixe — passation à prévoir ») et ne lance
  plus de lot neuf, il finit celui en cours ; **au second au plus tard**, à une fin de file naturelle avant, ou au premier
  signe de saturation, il **recommande la passation en la justifiant** (le contexte mesuré, ce qui reste de la file, les signes
  vus) et **attend l'accord du porteur** : **un CdP ne passe jamais la main de lui-même**, ni ne l'annonce d'avance (« après
  ce chantier »). Garder la session pour un petit lot coûte moins qu'une relance (table) et évite les passations en chaîne.
  **Au-delà du second seuil, sans accord**, il ne lance plus aucun dev et redit sa recommandation en tête de chaque réponse.
- **Quand on mesure — trois moments** : **à chaque lot clos** (la ligne `Contexte : <N> jetons, dont <F> de charge fixe` du commit de
  clôture), **avant chaque lancement de dev**, et **au moins tous les dix échanges**.
- **Une compaction** (le produit peut compacter la conversation de lui-même) fait baisser le compte de jetons mais **perd ce
  que la session avait lu** : les règles, la fiche, le texte des cadrages ; les seuils ne disent plus rien de la fiabilité du
  CdP. **C'est le risque le plus probable** ([`DEPENDANCES_CLAUDE.md`](../DEPENDANCES_CLAUDE.md)). Dès qu'il la voit (le relevé
  la signale), le CdP **le dit au porteur en tête de réponse**, puis, **avant tout autre geste** : mesure par deux relevés ; relit
  **depuis le dépôt, pas depuis son résumé**, la méthode, le §0 et la file de son checkpoint, le cadrage et le rapport du lot en
  cours ; **vérifie sur le dépôt ce qu'il croit fait** (une clôture se constate à ses éléments, en tête de ce §6) ; et dit au
  porteur ce que son résumé avait faux ou oublié. *(Cas vécu : un lot annoncé à moitié clos, un contexte estimé six fois trop
  bas.)* La ligne `Contexte :` de la clôture suivante porte « compaction vue ».
- **Pas de passation avec un dev en vol** : la session qui passe la main attend la fin du lot, ou son arrêt ; la
  session neuve ne peut pas joindre par `SendMessage` le sous-agent de l'ancienne. Son travail n'est pas perdu pour
  autant : il pousse sa branche à chaque étape (§2).
- **Sur l'accord du porteur**, **le CdP passe la main**, d'un bloc, en une réponse ⟨; avec le tableau publié, la
  recommandation de passation finit par la ligne prête `passation, et publie le tableau`, et la publication part d'abord
  (« Le tableau des chantiers », ci-dessus)⟩ :
  1. le §0 du checkpoint du domaine (déjà rafraîchi à chaque lot clos, §6) complété sur l'état réel — où on en est, ce
     qui bloque, ce qui attend le porteur —, **sa file relue face à `chantiers.yaml`** (ce qui manque s'inscrit, ce qui est
     clos sort), **le corps du plan relu** face à l'état (le produit, les modules, les phases) **et dit au §0**,
     **les signes de saturation vus pendant la session notés (ou « aucun »)**, et la ligne fixe en tête
     vérifiée : elle nomme **tous les dépôts du domaine** (§7) ; **et le ménage du domaine** : l'historique du checkpoint,
     les études rendues et les revues closes vont à `<Dossier>/Archives/` (le checkpoint cite l'archive en une ligne), un
     statut de sous-projet ne garde que l'état courant, daté du jour, et un script ou une mesure de travail rejoint son lot.
     **Le plafond est une limite, pas une cible** : un checkpoint sous le plafond peut encore porter de l'historique, et
     ni l'arbitre ni le contrôleur ne le voient tout de suite *(cas vécu : à la relance de chaque CdP, un ménage a ramené
     un statut de suite de 36 à 5 Ko)* ;
  2. le témoin remis à « aucune — libre depuis <heure> » ;
  3. push ⟨, puis le miroir au projet⟩ ;
  4. **la ligne fixe du domaine** — seulement ici, une fois le témoin rendu —, sous « **Opus · conversation neuve dans le
     projet** » : « Tu es <CdP>. Reprends :
     rattache en accès push les dépôts <owner> <dépôts du domaine> (un clone à la fois), fais git pull dans <dépôt des
     vivants>, lis `<checkpoint du domaine>` en entier (§0 d'abord) et suis-le. » — la ligne exacte de chaque domaine
     est au README des vivants et en tête de son checkpoint.
- **Rien ne voyage hors du dépôt** : pas de prompt de reprise, ni « prochain numéro », ni version à venir dans un texte
  remis au porteur — un texte qui recopie l'état vieillit pendant que les autres CdP avancent.
- **La reprise peut être lancée par la session elle-même** : une tâche planifiée unique dont le prompt est la ligne
  fixe ; le porteur ouvre la session dans sa liste de tâches. Quand le porteur n'est pas là pour l'ouvrir, la ligne fixe suffit.
- **Au premier signe de saturation** avant le seuil (pertes de fil, contradictions, une décision oubliée) : la
  recommandation de passation, dès que le dev a rendu (jamais avec un dev en vol). **Chaque passation note les signes vus, ou
  « aucun »** : ces notes servent à recalibrer les seuils sur des mesures, pas sur une impression.
- Le contexte d'un sous-agent (dev, ou une lecture déléguée) ne compte pas dans celui du CdP ; son crédit, si.

---

## §7 · Les pièges du bac à sable

**Général** :
- **Le bac à sable ne garde rien d'une session à l'autre** : tout se reconstitue depuis les dépôts.
- **Une commande a un délai** (jusqu'à 600 s, à constater) ; au-delà, arrière-plan et **fichier témoin** écrit à la fin
  (une sonde `pgrep -f …` se trouve elle-même).
- **Plusieurs versions d'un interpréteur peuvent coexister** : la version par défaut n'est pas forcément celle de la
  production ; ⟨épingler la bonne⟩.
- **Exécuter un script crée des caches** (`.pyc`…) qui faussent les comptes : mesurer d'abord, tester sur une copie.
- **`cut -c` coupe l'UTF-8** : les documents se lisent avec un vrai langage.
- **Les fichiers du projet ne sont pas sur le disque** : l'outil du projet les rend en texte.
- **Un chantier introuvable dans `chantiers.yaml` est peut-être archivé** : le chercher par
  `python3 -B <Dossier>/archiver_chantiers.py chercher <id ou mot> --chantiers <Dossier>/chantiers.yaml --archives <Dossier>/Archives`
  (`--partout` : dans toutes les valeurs), jamais en recréant l'entrée.
- ⟨Avec un exécutant serveur : le dépôt d'ordres se rattache sans clone durable et s'écrit par un clone jetable (§4 bis) ; `resultats/` se lit par l'attente bornée du package, jamais par une boucle écrite à la main.⟩

**Git et GitHub** : voir `3_GITHUB.md` §5 du package — ni tag ni release depuis une session (l'action du dépôt les pose,
§2, étape 6) ; les branches finies partent par l'action de ménage du dépôt une fois outillée, jamais par une demande au porteur — avant,
Le porteur les supprime à la main, en lot ; clone
d'une seule branche ; lignes d'attribution ; aucun secret ; **`git fetch origin main` avant `git push`** (un clone peu
profond qui n'a pas fait `fetch` envoie l'arbre entier, que le proxy refuse pour sa taille — HTTP 413 ; ce n'est pas un
refus d'avance rapide). **La ligne fixe d'un domaine nomme tous ses dépôts**, en
accès push : le garde-fou d'une session refuse un rattachement que le porteur n'a pas demandé en toutes lettres, et la
ligne qu'il colle vaut cette demande. Un dépôt de plus en route : la session le demande au porteur en une ligne prête
(« dis-moi « rattache X » »).

⟨**Propres au projet, communs à tous ses domaines** : à compléter lot après lot — chaque piège payé une fois s'écrit ici.
Un piège qui ne touche qu'un produit va à sa fiche produit ou au checkpoint de son domaine (en tête de cette méthode).⟩

---

## §8 · Le coût visé

- **Un lot ordinaire** : dix à vingt minutes de dev, une réception de quelques minutes.
- **Un écran avec maquette du CdP** : de 15 minutes à 1 h 30 de dev ; la maquette validée en un ou deux tours.
- **Un addendum lancé par le CdP** : quelques minutes, sans un geste du porteur.
- **Le CdP note son propre coût** à chaque passation : contexte mesuré, signes de saturation vus, premiers postes.

---

*Rédigé par <session> le <date>, à l'amorçage du projet (R1), depuis le package méthode CdP v<n>.*
