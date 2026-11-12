#!/bin/sh
# Attente bornée du compte rendu d'un ordre — modèle du package méthode CdP (méthode §4 bis, guide de l'exécutant
# serveur §3). À copier dans <Dossier>/outils_cdp/ du dépôt des vivants, avec les deux valeurs ci-dessous remplacées.
#
# Lit resultats/<id>.md du dépôt d'ordres par l'API de GitHub (`gh`, déjà branché au proxy des sessions), toutes les
# INTERVALLE secondes, jusqu'à ce qu'il existe avec un statut final, ou au délai (240 s par défaut : sous la coupure des
# 300 s d'une commande de session). Imprime le compte rendu. Le code de sortie dit le statut, pour que l'outil de la
# session n'affiche pas « erreur » sur un ordre réussi :
#   0 réussi · 1 refusé, échec ou interrompu · 2 aucun compte rendu au délai (ou appel invalide) · 3 encore « en cours »
# Une attente se fait par ce script, jamais par une boucle écrite à la main.
#
# Usage : sh <Dossier>/outils_cdp/attendre_compte_rendu.sh <id> [délai en secondes]
#   <id> : AAAA-MM-JJ-NN, l'identifiant de l'ordre. Le propriétaire et le nom du dépôt d'ordres se changent ci-dessous,
#   ou à l'appel : PROPRIETAIRE=… DEPOT_ORDRES=… sh attendre_compte_rendu.sh <id>.

# ── Valeurs de ce projet : à remplacer (les valeurs d'exemple font refuser l'appel) ──
PROPRIETAIRE=${PROPRIETAIRE:-mon-compte}
DEPOT_ORDRES=${DEPOT_ORDRES:-mon-projet-ordres}
INTERVALLE=${INTERVALLE:-15}
# ─────────────────────────────────────────────────────────────────────────────────────

set -u
ID=${1:?usage : attendre_compte_rendu.sh <id> [délai_s]}
DELAI=${2:-240}
if [ "$PROPRIETAIRE/$DEPOT_ORDRES" = "mon-compte/mon-projet-ordres" ]; then
    echo "valeurs d'exemple : remplacer PROPRIETAIRE et DEPOT_ORDRES en tête du script" >&2
    exit 2
fi
case "$ID" in [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;; *) echo "identifiant invalide : $ID" >&2; exit 2;; esac
case "$DELAI" in ''|*[!0-9]*) echo "délai invalide : $DELAI" >&2; exit 2;; esac
case "$INTERVALLE" in ''|*[!0-9]*) echo "intervalle invalide : $INTERVALLE" >&2; exit 2;; esac
FIN=$(( $(date +%s) + DELAI ))
TEXTE=""
while :; do
    TEXTE=$(gh api "repos/$PROPRIETAIRE/$DEPOT_ORDRES/contents/resultats/$ID.md" \
        -H "Accept: application/vnd.github.raw" 2>/dev/null) || TEXTE=""
    STATUT=$(printf '%s\n' "$TEXTE" | sed -n '1s/^Statut : //p')
    if [ -n "$STATUT" ] && [ "$STATUT" != "en cours" ]; then break; fi
    [ "$(date +%s)" -ge "$FIN" ] && break
    sleep "$INTERVALLE"
done
if [ -z "$TEXTE" ]; then echo "aucun compte rendu pour $ID après $DELAI s"; exit 2; fi
printf '%s\n' "$TEXTE"
case "$STATUT" in
    "réussi") exit 0 ;;
    "en cours") echo; echo "(toujours en cours après $DELAI s : relancer l'attente)"; exit 3 ;;
    *) exit 1 ;;
esac
