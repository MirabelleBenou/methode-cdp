#!/usr/bin/env python3
"""Contexte de la session au dernier tour — la mesure de la passation, en repli.

La mesure d'une session se fait par deux relevés de la skill `explain-usage` (méthode §6, « La passation ») : depuis
novembre 2026, les sessions récentes ne gardent plus de journal local, et ce script n'a plus rien à lire. Il reste pour
une session qui en a un ; sans journal, il dit où il a cherché et renvoie aux deux relevés.

    python3 -B contexte.py [<journal.jsonl>]

Outil jetable du CdP (copié dans <Dossier>/outils_cdp/). Lit le journal de la session et
additionne, pour un tour, input_tokens + cache_read_input_tokens +
cache_creation_input_tokens. C'est la taille du contexte, pas le cumul consommé depuis le
début de la session. Il écrit trois lignes : le contexte au dernier tour, la charge fixe
(le contexte du premier tour, avant toute lecture : instructions système, définitions des
outils, instructions du projet, mémoire), et le travail au-dessus de la charge fixe (la
différence) — celui que comparent les seuils de la méthode §6. Un journal d'un seul tour
rend un travail de 0.

Le journal est celui qu'on donne en argument ; sans argument, le plus récent de
~/.claude/projects/*/*.jsonl, en écartant tout fichier sous un dossier « subagents/ ». Seules
les lignes de la session principale comptent : une ligne marquée « "isSidechain": true » (un
sous-agent) est ignorée, une ligne illisible est sautée ; le premier tour est la première ligne
« usage » de la session principale, lue avec les mêmes règles que la dernière. Sans journal ou sans ligne « usage »,
le script le dit en une ligne (sur la sortie d'erreur : les dossiers cherchés, et le renvoi aux deux relevés) et sort
en code 1. Si le journal porte
une marque de compactage (« "isCompactSummary": true » ou « "subtype": "compact_boundary" »),
une quatrième ligne, après les trois, le dit : la mesure porte sur le contexte compacté.

Python 3.11 et plus, bibliothèque standard seulement.
"""
import glob
import json
import os
import sys

CLES = ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
RACINE_JOURNAUX = "~/.claude/projects"
RENVOI = "mesurer par deux relevés de la skill explain-usage (méthode §6, « La passation »)"


def journal_recent():
    """Le journal le plus récent de ~/.claude/projects/*/*.jsonl hors dossier « subagents/ » ; None s'il n'y en a pas."""
    candidats = [c for c in glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl"))
                 if "subagents" not in os.path.normpath(c).split(os.sep) and os.path.isfile(c)]
    return max(candidats, key=os.path.getmtime) if candidats else None


def dossiers_cherches():
    """Où journal_recent() a cherché, en une phrase : le dossier des projets, et ce qu'il y a trouvé."""
    racine = os.path.expanduser(RACINE_JOURNAUX)
    if not os.path.isdir(racine):
        return f"{racine}/*/ (dossier absent)"
    sous = sorted(os.path.basename(d) for d in glob.glob(os.path.join(racine, "*")) if os.path.isdir(d))
    if not sous:
        return f"{racine}/*/ (aucun sous-dossier)"
    vus = ", ".join(sous[:5]) + (f" et {len(sous) - 5} autre(s)" if len(sous) > 5 else "")
    return f"{racine}/*/ ({len(sous)} sous-dossier(s) : {vus} ; aucun journal .jsonl hors « subagents/ »)"


def mesurer(chemin):
    """(premier « usage » de la session principale ou None, dernier « usage » ou None, compactage vu ?)."""
    premier, usage, compactage = None, None, False
    with open(chemin, encoding="utf-8", errors="replace") as journal:
        for ligne in journal:
            try:
                objet = json.loads(ligne)
            except ValueError:
                continue
            if not isinstance(objet, dict) or objet.get("isSidechain") is True:
                continue
            if objet.get("isCompactSummary") is True or objet.get("subtype") == "compact_boundary":
                compactage = True
            message = objet.get("message")
            if isinstance(message, dict) and isinstance(message.get("usage"), dict) and message["usage"]:
                usage = message["usage"]
                if premier is None:
                    premier = usage
    return premier, usage, compactage


def somme(usage):
    """Le contexte d'un tour : la somme des trois compteurs (un compteur absent ou illisible vaut zéro)."""
    return sum(v for v in (usage.get(k, 0) for k in CLES) if isinstance(v, (int, float)))


def milliers(n):
    return f"{n:,}".replace(",", " ")


def main(argv):
    chemin = argv[0] if argv else journal_recent()
    if not chemin:
        print(f"contexte : aucun journal trouvé ; dossiers cherchés : {dossiers_cherches()} ; {RENVOI}", file=sys.stderr)
        return 1
    try:
        premier, usage, compactage = mesurer(chemin)
    except OSError as erreur:
        print(f"contexte : journal illisible ({chemin}) : {erreur.strerror or erreur}", file=sys.stderr)
        return 1
    if usage is None:
        print(f"contexte : aucune ligne usage dans {chemin} ; {RENVOI}", file=sys.stderr)
        return 1
    total, fixe = somme(usage), somme(premier)
    print(f"contexte au dernier tour : {milliers(total)} jetons")
    print(f"charge fixe (premier tour) : {milliers(fixe)} jetons")
    print(f"travail au-dessus de la charge fixe : {milliers(total - fixe)} jetons")
    if compactage:
        print("compactage vu : la mesure porte sur le contexte compacté")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
