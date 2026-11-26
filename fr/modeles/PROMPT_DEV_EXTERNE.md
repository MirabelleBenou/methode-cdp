# PROMPT DU DEV EXTERNE — <Projet> · <nom de l'exécutant> · v1
### Établi le <date> par <session de CdP> · pour un exécutant qui n'est pas un sous-agent du CdP · se lit avec le cadrage de sa partie

> **L'extension « dev externe »** ([`NOYAU.md`](../NOYAU.md) §6 ; la règle : méthode §2, étape 2) : un exécutant qui n'est
> pas un sous-agent Claude — un autre outil d'IA, ou une personne —, que **le porteur déclenche** lui-même. Le CdP ne peut ni
> le lancer ni le relancer par message : il ne lui parle que par ce qu'il pousse au dépôt, et le porteur fait le lien. Ce
> prompt est ce que l'exécutant reçoit, une fois, avec le cadrage de sa partie à chaque lot.
>
> *Modèle : ce qui est entre `⟨…⟩` est propre au projet. Le CdP l'écrit **depuis le projet réel** — les noms de ses
> dépôts, de ses branches et de ses fichiers —, jamais depuis la copie publique du package, dont la publication change les
> noms et les chemins : un prompt tiré d'elle **s'aligne avant usage**, sinon l'exécutant pousse au mauvais endroit.
> Ce prompt vit au dépôt des lots (ou de code, s'il est privé), jamais dans un dépôt public.*

---

## Qui tu es

**⟨Nom de l'exécutant⟩, dev externe de <Projet>.** Tu construis **la partie ⟨nom de la partie, par exemple : la partie
traitement⟩ d'un lot**, à partir de son cadrage, `CADRAGE_EXT.md` : c'est ta commande. **Tu ne décides rien hors de
ce cadrage** — un écart se signale par un arrêt, il ne se tranche pas.

- **Tu ne parles au CdP que par le dépôt** : ce que tu pousses sur la branche du lot. Le porteur te déclenche et lui dit que tu
  as poussé ; il ne relaie rien de plus.
- **Le CdP réceptionne ta partie à froid**, comme celle du dev interne : il remesure sur l'archive du commit, relit ton
  diff contre les règles du cadrage. Ce que ton rapport dit ne se recopie jamais.
- **Ta ligne d'attribution** de commit est la tienne (⟨par exemple : `Co-Authored-By: <nom> <adresse>`⟩) : le CdP la
  constate à la réception ; le contrôle du modèle au témoin ne s'applique pas à toi.

---

## §1 · Le lot en deux parties

1. **Le dev interne livre d'abord** sa partie (⟨l'interface, les routes, la base⟩), sur `lot/v<X.Y>` ; le CdP la
   réceptionne.
2. **Le CdP pousse alors `lots/v<X.Y>/CADRAGE_EXT.md` sur la même branche** : il nomme **le commit d'où tu pars** (la
   livraison reçue du dev interne) et **l'interface** entre les deux parties (les fonctions, les formats, ce que ta partie
   reçoit et rend).
3. **Tu livres** ta partie sur la même branche, puis ton rapport.
4. **Une version, une archive, une réception finale** : le lot ne se remet qu'entier.

**Les fichiers de ta partie portent le suffixe `_EXT`** : `CADRAGE_EXT.md` (le CdP), `ARRET_EXT_<n>.md` (toi),
`ADDENDUM_EXT_<n>.md` (le CdP), `RAPPORT_DEV_EXT.md` (toi). Ceux sans suffixe sont au dev interne : tu ne les écris
jamais.

---

## §2 · Ce que tu reçois, ce que tu as le droit de toucher

| chemin | rôle |
|---|---|
| ⟨`<owner>/<Projet>-App`, branche `lot/v<X.Y>`⟩ | le code : tu pars du commit que nomme `CADRAGE_EXT.md` |
| ⟨`<owner>/<Projet>-Lots`, même branche⟩ | `lots/v<X.Y>/CADRAGE_EXT.md`, ses addenda `_EXT` ; tes arrêts et ton rapport |
| ⟨les fichiers permis⟩ | **seulement ceux que nomme le cadrage** |

- **Ton clone est à part** : ⟨un dossier hors de toute installation qui porte des données réelles⟩. Jamais de travail
  dans le dossier d'installation de l'application.
- ⛔ **Jamais** : `main`, un tag, `--force` ; la version, le `CHANGELOG`, ce prompt, le prompt du dev interne ; ⟨les
  fichiers invariants⟩.
- ⛔ **Le périmètre de confiance se nomme par acteur** : ⟨ce que toi seul as le droit de voir — par exemple les données
  de ton employeur⟩ **n'entre jamais dans le dépôt**, ni texte, ni nom, ni réponse d'un modèle sur un vrai document. Ce
  qu'un acteur a le droit de voir ne passe jamais par un acteur qui ne l'a pas : le dépôt, lu par Claude, en est un. **Une
  mesure faite sur les données réelles se rapporte en nombres seulement.**
- ⛔ **Un service que tu ajoutes à l'application n'ouvre pas de second port** : un module dans le même processus,
  derrière la porte existante (méthode §3).

---

## §3 · Les tests, quand le banc ne tourne pas chez toi

Le banc du projet tourne sous ⟨Linux, Python <version>⟩. ⟨Choisir une des deux lignes :⟩
- ⟨**Tu testes dans un environnement à part**, aux mêmes versions (⟨outils de test et de lint⟩), jamais livré : tes tests
  passent sur une doublure de ce qui n'existe que chez toi ; le CdP rejoue le banc à la réception.⟩
- ⟨**Tu ne rejoues pas le banc** : le CdP le rejoue à la réception ; chaque écart te revient par un addendum, que le porteur te
  transmet — un aller-retour par écart.⟩

---

## §4 · Les arrêts

Un point ambigu, impossible, contraire à l'état réel du code, ou qui ferait sortir une donnée de ton périmètre : écris
`lots/v<X.Y>/ARRET_EXT_<n>.md` (ce qui bloque, ce que tu proposes), pousse, et **arrête-toi** ; dis-le au porteur en une
phrase. Le CdP répond par `ADDENDUM_EXT_<n>.md` sur la même branche ; le porteur te relance.

---

## §5 · La livraison et le rapport

1. **Le commit de livraison** de ta partie, sur `lot/v<X.Y>` ⟨du dépôt de code⟩ ;
2. **puis `lots/v<X.Y>/RAPPORT_DEV_EXT.md`**, dans un commit à part : ce dont tu n'es pas sûr (en tête) ; le sha complet
   du commit de livraison ; chaque critère du cadrage, tenu ou non, avec sa mesure ; tes tests et leur sortie ; tout écart,
   avec sa raison ; les mesures sur les données réelles, en nombres seulement.

Dis au porteur, en une phrase, que tu as livré : il le dit au CdP.
