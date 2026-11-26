#!/bin/sh
# Pose d'un ordre au dépôt d'ordres, sans jamais en écraser un — modèle du package méthode CdP (méthode §4 bis, guide
# de l'exécutant serveur §3). À copier dans <Dossier>/outils_cdp/ du dépôt des vivants, à côté de
# attendre_compte_rendu.sh, avec les deux valeurs ci-dessous remplacées.
#
# Le CdP prépare l'ordre : un JSON dont "id" vaut "@ID@" (il ne choisit jamais le numéro). Le script clone le dépôt
# d'ordres dans un dossier jetable, prend le numéro suivant du jour dans ordres/, écrit ordres/<id>.json en refusant
# l'écrasement (un « if » qui sort, et noclobber devant la redirection), vérifie que le commit n'est qu'une ligne
# « A ordres/<id>.json », et pousse sur main. Push refusé (un autre ordre est passé entre-temps) : tout se refait dans
# un clone neuf, au numéro suivant, trois essais au plus, sans nouveau go — le numéro se prend par l'écriture. Le clone
# s'efface à la sortie, quoi qu'il arrive. Un ordre se pose par ce script, jamais par une commande écrite à la main.
#
# Variables : ATTRIBUTION (obligatoire : les lignes d'attribution du commit, celles de la session qui pose l'ordre) ;
#   FUSEAU (en tête, ci-dessous) : le fuseau qui donne le jour de l'identifiant AAAA-MM-JJ-NN — UTC par défaut, à régler
#   sur celui du porteur (par exemple Europe/Paris), sinon un ordre posé tard le soir prend la date du lendemain ou de la
#   veille ; DEPOT_ORDRES_URL et DATE_ORDRE (AAAA-MM-JJ) remplacent l'adresse et la date du jour : elles servent aux
#   tests, qui ne touchent jamais le vrai dépôt.
# Un push refusé parce qu'un autre a écrit entre-temps se refait au numéro suivant ; un refus d'accès (403, droit
#   d'écriture manquant) ne se refait pas : code 6, et le message le dit.
# Succès : la dernière ligne de la sortie est l'identifiant seul (le reste va sur la sortie d'erreur). Code de sortie :
#   0 posé · 1 usage, valeurs d'exemple, ATTRIBUTION ou JSON invalide (rien n'est cloné), ou plus de numéro libre ce
#   jour · 2 clone impossible · 3 push refusé trois fois · 4 fichier déjà là (jamais écrasé) · 5 ajout non conforme
#   (jamais de commit) · 6 accès refusé (403 : aucun nouvel essai)
# Usage : ATTRIBUTION='<lignes>' sh <Dossier>/outils_cdp/poser_ordre.sh <ordre.json>

# ── Valeurs de ce projet : à remplacer (les valeurs d'exemple font refuser l'appel) ──
PROPRIETAIRE=${PROPRIETAIRE:-mon-compte}
DEPOT_ORDRES=${DEPOT_ORDRES:-mon-projet-ordres}
FUSEAU=${FUSEAU:-UTC}                       # le fuseau du jour de l'identifiant : celui du porteur
# ─────────────────────────────────────────────────────────────────────────────────────

set -u

ORDRE=${1:-}
if [ -z "$ORDRE" ] || [ "$#" -ne 1 ]; then
    echo "usage : ATTRIBUTION='...' poser_ordre.sh <ordre.json>" >&2; exit 1
fi
if [ -z "${DEPOT_ORDRES_URL:-}" ] && [ "$PROPRIETAIRE/$DEPOT_ORDRES" = "mon-compte/mon-projet-ordres" ]; then
    echo "valeurs d'exemple : remplacer PROPRIETAIRE et DEPOT_ORDRES en tête du script" >&2; exit 1
fi
if [ -z "${ATTRIBUTION:-}" ]; then
    echo "ATTRIBUTION absente : les lignes d'attribution du commit sont obligatoires" >&2; exit 1
fi
if [ ! -f "$ORDRE" ]; then
    echo "ordre introuvable : $ORDRE" >&2; exit 1
fi
URL=${DEPOT_ORDRES_URL:-https://github.com/$PROPRIETAIRE/$DEPOT_ORDRES}
DATE=${DATE_ORDRE:-$(TZ=$FUSEAU date +%Y-%m-%d)}
case "$DATE" in
    [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;;
    *) echo "date invalide : $DATE" >&2; exit 1 ;;
esac

# Lecture et vérification du JSON (python3 -I : rien du dossier courant n'est importé). « check » imprime l'action puis
# demande_par, une ligne chacune ; « emit » imprime l'ordre, seul « @ID@ » de la valeur de "id" remplacé, le reste à
# l'octet.
PY=$(cat <<'FIN_PY'
import json, re, sys

def lire(chemin):
    with open(chemin, 'rb') as f:
        brut = f.read()
    try:
        obj = json.loads(brut.decode('utf-8'))
    except (UnicodeDecodeError, ValueError) as e:
        raise SystemExit('JSON illisible : %s' % e)
    if not isinstance(obj, dict):
        raise SystemExit("l'ordre doit être un objet JSON")
    if obj.get('id') != '@ID@':
        raise SystemExit('le champ "id" doit valoir "@ID@"')
    for champ in ('action', 'demande_par'):
        v = obj.get(champ)
        if not isinstance(v, str) or not v.strip():
            raise SystemExit('le champ "%s" est absent ou vide' % champ)
    return brut, obj

MOTIF = re.compile(rb'("id"\s*:\s*")@ID@(")')

def poser(brut, obj, ident):
    if len(MOTIF.findall(brut)) != 1:
        raise SystemExit('"id": "@ID@" doit figurer une seule fois dans le texte de l\'ordre')
    neuf = MOTIF.sub(lambda m: m.group(1) + ident.encode('ascii') + m.group(2), brut)
    if json.loads(neuf.decode('utf-8')) != dict(obj, id=ident):
        raise SystemExit("le remplacement de l'id change autre chose que l'id")
    return neuf

mode, chemin = sys.argv[1], sys.argv[2]
brut, obj = lire(chemin)
if mode == 'check':
    poser(brut, obj, '0000-00-00-00')
    ligne = lambda s: ' '.join(s.split())
    sys.stdout.buffer.write((ligne(obj['action']) + '\n' + ligne(obj['demande_par']) + '\n').encode('utf-8'))
elif mode == 'emit':
    sys.stdout.buffer.write(poser(brut, obj, sys.argv[3]))
else:
    raise SystemExit('mode inconnu')
FIN_PY
)

INFOS=$(python3 -I -c "$PY" check "$ORDRE") || { echo "ordre invalide : $ORDRE" >&2; exit 1; }
ACTION=$(printf '%s\n' "$INFOS" | sed -n 1p)
DEMANDE=$(printf '%s\n' "$INFOS" | sed -n 2p)

export GIT_TERMINAL_PROMPT=0
TMP=$(mktemp -d "${TMPDIR:-/tmp}/poser_ordre.XXXXXX") || { echo "dossier temporaire impossible" >&2; exit 2; }
trap 'rm -rf "$TMP"' EXIT
trap 'exit 1' HUP INT TERM

# Un essai complet (clone neuf, numéro, écriture, ajout, commit, push). Retour : 0 posé · 3 push refusé (un autre a
# écrit : nouvel essai) · 6 accès refusé · autre = fin.
essai() {
    CLONE="$TMP/clone"
    rm -rf "$CLONE"
    if ! git clone -q --depth 1 --branch main "$URL" "$CLONE" 2>"$TMP/clone.err"; then
        cat "$TMP/clone.err" >&2; echo "clone impossible : $URL" >&2; return 2
    fi

    # Le numéro : le plus grand du jour dans ordres/, plus un, sur deux chiffres.
    MAX=0
    for F in "$CLONE/ordres/$DATE"-[0-9][0-9].json; do
        { [ -e "$F" ] || [ -L "$F" ]; } || continue
        N=${F##*-}; N=${N%.json}; N=${N#0}
        [ -n "$N" ] || N=0
        [ "$N" -gt "$MAX" ] && MAX=$N
    done
    SUIVANT=$((MAX + 1))
    if [ "$SUIVANT" -gt 99 ]; then
        echo "plus de numéro libre pour $DATE (99 ordres au dépôt)" >&2; return 1
    fi
    ID="$DATE-$(printf '%02d' "$SUIVANT")"
    FICHIER="$CLONE/ordres/$ID.json"

    # L'écriture refuse l'écrasement par construction : un « if » qui sort, et noclobber devant la redirection.
    mkdir -p "$CLONE/ordres"
    if [ -e "$FICHIER" ] || [ -L "$FICHIER" ]; then
        echo "ordre $ID déjà au dépôt : jamais écrasé" >&2; return 4
    fi
    set -C
    python3 -I -c "$PY" emit "$ORDRE" "$ID" >"$FICHIER"
    RC=$?
    set +C
    if [ "$RC" -ne 0 ]; then
        echo "écriture de ordres/$ID.json refusée ou impossible" >&2; return 4
    fi

    # Le commit n'est qu'un ajout : une seule ligne « A<TAB>ordres/<id>.json », sinon rien ne part.
    git -C "$CLONE" add -- "ordres/$ID.json" || { echo "git add impossible" >&2; return 5; }
    ATTENDU=$(printf 'A\tordres/%s.json' "$ID")
    STATUT=$(git -C "$CLONE" diff --cached --name-status)
    if [ "$STATUT" != "$ATTENDU" ]; then
        echo "ajout non conforme (attendu : $ATTENDU) :" >&2; printf '%s\n' "$STATUT" >&2; return 5
    fi

    # Une identité de repli seulement si le git de la session n'en a pas.
    if [ -z "$(git -C "$CLONE" config user.name 2>/dev/null)" ]; then
        export GIT_AUTHOR_NAME="${GIT_AUTHOR_NAME:-CdP (poser_ordre)}" GIT_COMMITTER_NAME="${GIT_COMMITTER_NAME:-CdP (poser_ordre)}"
    fi
    if [ -z "$(git -C "$CLONE" config user.email 2>/dev/null)" ]; then
        export GIT_AUTHOR_EMAIL="${GIT_AUTHOR_EMAIL:-poser-ordre@noreply.invalid}" GIT_COMMITTER_EMAIL="${GIT_COMMITTER_EMAIL:-poser-ordre@noreply.invalid}"
    fi
    printf '%s\n\n%s\n' "Ordre $ID : $ACTION ($DEMANDE)" "$ATTRIBUTION" \
        | git -C "$CLONE" commit -q -F - >/dev/null || { echo "git commit impossible" >&2; return 5; }

    if git -C "$CLONE" push -q origin HEAD:main 2>"$TMP/push.err"; then
        return 0
    fi
    sed 's/^/  push : /' "$TMP/push.err" >&2
    if grep -qiE 'returned error: 403|403 Forbidden|Permission to .* denied|write access .* not granted' "$TMP/push.err"; then
        echo "accès refusé (403) au dépôt d'ordres : aucun nouvel essai ; vérifier le rattachement en écriture" >&2
        return 6
    fi
    return 3
}

ESSAI=0
RC=3
while [ "$ESSAI" -lt 3 ]; do
    ESSAI=$((ESSAI + 1))
    essai
    RC=$?
    rm -rf "$TMP/clone"
    [ "$RC" -eq 3 ] || break
    echo "push refusé (essai $ESSAI sur 3) : un autre ordre est passé entre-temps" >&2
done
if [ "$RC" -ne 0 ]; then
    [ "$RC" -ne 3 ] || echo "push refusé trois fois : aucun ordre posé" >&2
    exit "$RC"
fi
echo "ordre $ID posé ($ACTION)" >&2
printf '%s\n' "$ID"
exit 0
