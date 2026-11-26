# CHANGELOG — <Projet>

Ce qui change pour l'utilisateur, version par version, la plus récente en tête.

### Numéros de version

⟨publié par release⟩ Chaque version est une release GitHub, au tag `<PRÉFIXE>-V<majeure>.<mineure>.<correctif>`.

- **Majeure** (**x**.0.0) : une refonte, ou un format de fichier qui change en cassant ce qui le lit.
- **Mineure** (1.**x**.0) : un outil, un écran ou une fonction neufs, ou un changement visible partout.
- **Correctif** (1.2.**x**) : des corrections.
- ⟨Servi avant d'être publié : `<PRÉFIXE>-V<x.y.z>+<n>`, le n-ième lot depuis cette release.⟩ `<PRÉFIXE>` : des
  majuscules seules.

## Unreleased

**<Un titre en gras par changement, pour l'utilisateur : le texte du cadrage, mot pour mot.>**

- <Le résultat, en une ou deux puces — jamais un chemin, ni le jargon des lots ; « rien de visible ne change » quand
  c'est le cas ; une puce « Problème connu : … » s'il en reste un.>
- ⟨À déposer après la release : <quoi, d'où, vers où> — seulement si le lot produit une donnée dérivée.⟩

## <PRÉFIXE>-V<x.y.z> — <date>

**<…>**

- <…>

<!-- Mode d'emploi du modèle (méthode §2, étape 6) — à supprimer à la copie.
- Le bloc « Numéros de version » est l'en-tête : les notes de chaque release finissent par un paragraphe
  « ## Numéros de version » qui le reprend mot pour mot, et l'action de release le vérifie (outils/release.py).
- Publié par release : chaque lot complète « Unreleased », ses entrées posées directement, jamais sous un titre de lot ni
  de numéro de dev (une suite à plusieurs outils peut les ranger par outil, ### <Outil>). À la release, que le porteur
  demande, le CdP renomme « Unreleased » en `<TAG> — <date>` et rouvre en tête une section « Unreleased » vide ; la
  release finit par les dépôts que la section marque « à déposer ».
- Déployé à chaque lot : chaque lot ouvre son entrée `v<X.Y> — <date>`, la version qu'il a calculée en prenant le
  livrable ; « Unreleased » reste vide, ou se supprime. Le bloc « Numéros de version », marqué ⟨publié par release⟩, se
  remplace alors par sa propre phrase (une version par lot, sa règle : méthode §2, étape 6), ou se retire.
- La langue est celle du dépôt ; un dépôt en anglais titre le bloc « Version numbers » (et règle TITRE_NUMEROS du script).
-->
