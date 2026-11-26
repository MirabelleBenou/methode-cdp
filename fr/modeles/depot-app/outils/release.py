"""Publie une release GitHub depuis une branche release/** — modèle du package méthode CdP (méthode §2, étape 6), lancé
par l'action .github/workflows/release.yml du dépôt de code. Bibliothèque standard seule.

    python3 outils/release.py      lit GITHUB_REPOSITORY, GITHUB_REF_NAME, GITHUB_TOKEN ; code 0 si tout va bien, 1 sinon

Pourquoi : une session ne peut ni pousser un tag ni créer une release (le push d'un tag coupe, l'API répond 403) ;
elle peut pousser une branche. Le CdP pousse release/<TAG> sur la ligne de go du porteur ; cette action contrôle, puis
pose le tag et la release, fichiers joints.

Branche release/<PRÉFIXE>-V<x.y.z> : publication. Branche release/essai-<nom> : les mêmes contrôles, rien n'est créé.
La branche part d'un commit C (la tête de main) et ne lui ajoute que des fichiers sous .release/ : notes.md (le texte
de la release), assets/<nom> (les fichiers joints), manifest.json poussé en dernier ({"tag", "title", "commit": C,
"assets": [{"name", "size", "sha256"}]}, clés exactes). Un fichier trop gros pour un push arrive en morceaux
<nom>.part001, .part002… : ils sont joints hors du dépôt, puis le fichier joint est contrôlé et téléversé.
Sans .release/manifest.json sur la branche : rien n'est fait.

Les sept contrôles, dans l'ordre ; le premier en défaut arrête tout : 1 le nom de la branche et le manifeste ; 2 C est
un ancêtre de la tête, la branche ne change rien hors de .release/, et, en publication, C est la tête de main ; 3 le
CHANGELOG de C a un titre « ## <tag> — » ; 4 ni le tag ni une release (brouillon compris) n'existent ; 5 chaque fichier a
la taille et le sha256 du manifeste, aucun autre fichier ; 6 notes.md n'est pas vide ; 7 notes.md finit par le
paragraphe « ## <TITRE_NUMEROS> », mot pour mot le bloc « ### <TITRE_NUMEROS> » de l'en-tête du CHANGELOG de C.
La publication : un brouillon, les fichiers téléversés et relus, la publication (qui crée le tag sur C), la release
relue, la branche supprimée. Un échec : le brouillon supprimé s'il se relit encore brouillon (jamais une release publiée), .release/FAILED.md poussé sur la branche, code 1. Un
essai pousse .release/CHECK.md (une ligne par contrôle). Le git et l'API passent par l'objet Deps, que les tests
remplacent. Le jeton ne s'écrit jamais : tout texte sorti (journal, FAILED.md, CHECK.md) passe par Deps.scrub.
"""
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# ── Valeurs de ce projet : à adapter ──
PREFIXE = os.environ.get("PREFIXE_TAG", "X")      # le tag est <PREFIXE>-V<x.y.z>, PREFIXE en majuscules seules (le
                                                  # contrôle 4 du vérificateur ne lit que celles-là) ; l'action le passe
TITRE_NUMEROS = "Numéros de version"              # le titre du bloc de l'en-tête du CHANGELOG que les notes reprennent
RE_FICHIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")  # les noms permis des fichiers joints
# ──────────────────────────────────────

API_DEFAUT = "https://api.github.com"
BOT_NOM = "github-actions[bot]"
BOT_MAIL = "41898283+github-actions[bot]@users.noreply.github.com"
TAILLE_MAX = 2 * 1024 ** 3
DOSSIER = ".release"
CLES_MANIFESTE = ("tag", "title", "commit", "assets")
CLES_FICHIER = ("name", "size", "sha256")
RE_BRANCHE_ESSAI = re.compile(r"release/essai-[A-Za-z0-9._-]+")
RE_COMMIT = re.compile(r"[0-9a-f]{40}")
RE_SHA = re.compile(r"[0-9a-f]{64}")


def re_tag():
    return re.compile(re.escape(PREFIXE) + r"-V\d+\.\d+\.\d+")


class Echec(Exception):
    """Un contrôle ou une étape de la publication a échoué ; `quoi` le nomme."""

    def __init__(self, quoi, message):
        super().__init__(message)
        self.quoi = quoi
        self.message = message


class Git:
    def __init__(self, cwd):
        self.cwd = str(cwd)

    def run(self, *args, check=True):
        p = subprocess.run(["git", *args], cwd=self.cwd, capture_output=True, text=True, encoding="utf-8",
                           errors="replace")
        if check and p.returncode != 0:
            raise RuntimeError(f"git {args[0]} a échoué : {(p.stderr or p.stdout).strip()}")
        return p


class Api:
    """L'API REST de GitHub. request(méthode, chemin_ou_url, corps=None, fichier=None) -> (statut, objet JSON ou None)."""

    def __init__(self, jeton, base=API_DEFAUT):
        self.jeton = jeton
        self.base = base

    def request(self, methode, chemin, corps=None, fichier=None):
        url = chemin if chemin.startswith("https://") else self.base + chemin
        h = {"Authorization": f"Bearer {self.jeton}", "Accept": "application/vnd.github+json",
             "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "release-action"}
        data = None
        if corps is not None:
            data = json.dumps(corps).encode("utf-8")
            h["Content-Type"] = "application/json"
        elif fichier is not None:
            data = open(fichier, "rb")
            h["Content-Type"] = "application/octet-stream"
            h["Content-Length"] = str(os.path.getsize(fichier))
        try:
            req = urllib.request.Request(url, data=data, headers=h, method=methode)
            try:
                with urllib.request.urlopen(req, timeout=600) as r:
                    statut, brut = r.status, r.read()
            except urllib.error.HTTPError as e:
                statut, brut = e.code, e.read()
        finally:
            if hasattr(data, "close"):
                data.close()
        try:
            return statut, (json.loads(brut.decode("utf-8")) if brut else None)
        except ValueError:
            return statut, None


class Deps:
    """Tout ce que les tests remplacent."""

    def __init__(self, git, api, depot, jeton="", now=time.time):
        self.git = git
        self.api = api
        self.depot = depot
        self.jeton = jeton
        self.now = now
        self.racine = Path(git.cwd)
        self.joints = {}  # nom du fichier -> fichier joint des morceaux (temporaire, hors du dépôt)
        self.tmp = None

    def dossier_temp(self):
        if self.tmp is None:
            self.tmp = Path(tempfile.mkdtemp(prefix="release-", dir=os.environ.get("RUNNER_TEMP") or None))
        return self.tmp

    def nettoyer(self):
        if self.tmp is not None:
            shutil.rmtree(self.tmp, ignore_errors=True)
        self.tmp, self.joints = None, {}

    def scrub(self, texte):
        texte = str(texte)
        if self.jeton:
            for secret in (self.jeton, base64.b64encode(f"x-access-token:{self.jeton}".encode()).decode()):
                texte = texte.replace(secret, "***")
        return texte

    def log(self, texte):
        print(self.scrub(texte), flush=True)

    def utc(self):
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(self.now()))


def _msg_api(statut, objet):
    m = objet.get("message") if isinstance(objet, dict) else None
    return f"HTTP {statut}" + (f" : {m}" if m else "")


def _appel(deps, quoi, methode, chemin, corps=None, fichier=None, ok=(200, 201, 204)):
    """Un appel d'API ; un statut hors `ok` ou une exception réseau est un Echec(quoi)."""
    try:
        statut, objet = deps.api.request(methode, chemin, corps=corps, fichier=fichier)
    except Exception as e:
        raise Echec(quoi, f"requête {methode} en échec : {deps.scrub(e)}")
    if statut not in ok:
        raise Echec(quoi, f"requête {methode} en échec ({_msg_api(statut, objet)})")
    return statut, objet


# ── les contrôles ─────────────────────────────────────────────────────────────────────────────

def _manifeste(brut, branche):
    """Contrôle 1 : (manifeste, essai)."""
    if not re.fullmatch(r"[A-Z]+", PREFIXE):
        raise Echec("1", f"le préfixe des tags « {PREFIXE} » doit être fait de majuscules seules (PREFIXE_TAG de l'action)")
    pub = re.fullmatch(r"release/(" + re_tag().pattern + r")", branche)
    essai = bool(RE_BRANCHE_ESSAI.fullmatch(branche))
    if not pub and not essai:
        raise Echec("1", f"la branche « {branche} » n'est ni release/{PREFIXE}-V<x.y.z> ni release/essai-<nom>")
    try:
        m = json.loads(brut)
    except ValueError as e:
        raise Echec("1", f"manifest.json n'est pas du JSON valide ({e})")
    if not isinstance(m, dict) or set(m) != set(CLES_MANIFESTE):
        raise Echec("1", f"les clés de manifest.json sont exactement {', '.join(CLES_MANIFESTE)}")
    if not isinstance(m["tag"], str) or not re_tag().fullmatch(m["tag"]):
        raise Echec("1", f"le tag du manifeste a la forme {PREFIXE}-V<x.y.z>")
    if not isinstance(m["title"], str) or not m["title"].strip():
        raise Echec("1", "le titre du manifeste est un texte non vide")
    if not isinstance(m["commit"], str) or not RE_COMMIT.fullmatch(m["commit"]):
        raise Echec("1", "le commit du manifeste a 40 caractères hexadécimaux minuscules")
    if not isinstance(m["assets"], list):
        raise Echec("1", "les fichiers du manifeste sont une liste")
    for a in m["assets"]:
        if (not isinstance(a, dict) or set(a) != set(CLES_FICHIER) or not isinstance(a["name"], str)
                or isinstance(a["size"], bool) or not isinstance(a["size"], int) or not isinstance(a["sha256"], str)
                or not RE_SHA.fullmatch(a["sha256"])):
            raise Echec("1", "chaque fichier du manifeste est {name, size (entier), sha256 (64 hex)} et rien d'autre")
    if pub and pub.group(1) != m["tag"]:
        raise Echec("1", f"la branche {branche} ne nomme pas le tag du manifeste, {m['tag']}")
    return m, essai


def _controle_commit(deps, m, essai):
    """Contrôle 2."""
    git, c = deps.git, m["commit"]
    if git.run("cat-file", "-e", f"{c}^{{commit}}", check=False).returncode != 0:
        raise Echec("2", f"le commit {c} n'est pas dans le dépôt")
    if git.run("merge-base", "--is-ancestor", c, "HEAD", check=False).returncode != 0:
        raise Echec("2", f"le commit {c} n'est pas un ancêtre de la tête de la branche")
    noms = [n for n in git.run("diff", "--name-only", "--no-renames", "-z", c, "HEAD").stdout.split("\0") if n]
    hors = [n for n in noms if not n.startswith(DOSSIER + "/")]
    if hors:
        raise Echec("2", f"la branche change des fichiers hors de {DOSSIER}/ : {', '.join(hors[:5])}")
    p = git.run("fetch", "--quiet", "origin", "+refs/heads/main:refs/remotes/origin/main", check=False)
    tete = git.run("rev-parse", "refs/remotes/origin/main", check=False).stdout.strip() if p.returncode == 0 else ""
    if tete != c and not essai:
        raise Echec("2", f"le commit {c} n'est pas la tête de main ({tete or 'main illisible'})")
    return (f"le commit est un ancêtre de la tête, seul {DOSSIER}/ change ; le commit est la tête de main : "
            + ("oui" if tete == c else "non"))


def _changelog(deps, m):
    p = deps.git.run("show", f"{m['commit']}:CHANGELOG.md", check=False)
    return p.stdout if p.returncode == 0 else None


def _controle_changelog(deps, m):
    texte, debut = _changelog(deps, m), f"## {m['tag']} — "
    if texte is None:
        raise Echec("3", "CHANGELOG.md absent au commit")
    if not any(ligne.startswith(debut) for ligne in texte.splitlines()):
        raise Echec("3", f"le CHANGELOG.md du commit n'a pas de titre qui commence par « {debut} »")
    return f"titre du CHANGELOG pour {m['tag']} trouvé"


def _controle_tag(deps, m):
    tag, depot = m["tag"], deps.depot
    try:
        statut, objet = deps.api.request("GET", f"/repos/{depot}/git/ref/tags/{tag}")
    except Exception as e:
        raise Echec("4", f"requête GET en échec : {deps.scrub(e)}")
    if statut == 200:
        raise Echec("4", f"le tag {tag} existe déjà")
    if statut != 404:
        raise Echec("4", f"le tag {tag} ne se lit pas ({_msg_api(statut, objet)})")
    page = 1
    while True:
        _, lst = _appel(deps, "4", "GET", f"/repos/{depot}/releases?per_page=100&page={page}", ok=(200,))
        if not isinstance(lst, list):
            raise Echec("4", "réponse inattendue à la liste des releases")
        if any(r.get("tag_name") == tag for r in lst):
            raise Echec("4", f"une release (peut-être un brouillon) porte déjà le tag {tag}")
        if len(lst) < 100:
            break
        page += 1
    return f"le tag {tag} est libre"


def _sha256(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def _morceaux(dossier, nom):
    """Les morceaux « <nom>.partNNN » présents : liste triée de (numéro, chemin)."""
    motif = re.compile(re.escape(nom) + r"\.part(\d{3})")
    trouves = [(int(mo.group(1)), p) for p in (dossier.iterdir() if dossier.is_dir() else [])
               for mo in [motif.fullmatch(p.name)] if mo and p.is_file()]
    return sorted(trouves)


def _controle_fichiers(deps, m):
    dossier = deps.racine / DOSSIER / "assets"
    if not m["assets"]:
        raise Echec("5", "le manifeste ne nomme aucun fichier")
    noms = [a["name"] for a in m["assets"]]
    if len(set(noms)) != len(noms):
        raise Echec("5", "un fichier est nommé deux fois")
    attendus = set()
    for a in m["assets"]:
        n = a["name"]
        if not RE_FICHIER.fullmatch(n) or re.search(r"\.part\d{3}$", n):
            raise Echec("5", f"le nom de fichier « {n} » n'est pas permis")
        f, morceaux = dossier / n, _morceaux(dossier, n)
        if f.is_file() and morceaux:
            raise Echec("5", f"le fichier {n} est là entier et en morceaux")
        if morceaux:
            for i, (num, p) in enumerate(morceaux, 1):
                if num != i:
                    raise Echec("5", f"{n} : les morceaux ne se suivent pas depuis part001 ({p.name})")
                attendus.add(p.name)
            f = deps.dossier_temp() / n
            with open(f, "wb") as sortie:
                for _, p in morceaux:
                    with open(p, "rb") as entree:
                        shutil.copyfileobj(entree, sortie, 1 << 20)
            deps.joints[n] = f
        elif not f.is_file():
            raise Echec("5", f"le fichier {n} n'est pas dans {DOSSIER}/assets/")
        else:
            attendus.add(n)
        taille = f.stat().st_size
        if taille != a["size"]:
            raise Echec("5", f"{n} : taille {taille}, le manifeste dit {a['size']}")
        if taille >= TAILLE_MAX:
            raise Echec("5", f"{n} fait 2 Gio ou plus")
        if _sha256(f) != a["sha256"]:
            raise Echec("5", f"{n} : le sha256 n'est pas celui du manifeste")
    en_trop = sorted(p.name for p in dossier.iterdir() if p.name not in attendus) if dossier.is_dir() else []
    if en_trop:
        raise Echec("5", f"fichiers de {DOSSIER}/assets/ hors du manifeste : {', '.join(en_trop[:5])}")
    return f"{len(noms)} fichier(s) conformes au manifeste"


def _notes(deps):
    f = deps.racine / DOSSIER / "notes.md"
    if not f.is_file():
        raise Echec("6", f"{DOSSIER}/notes.md manque")
    try:
        texte = f.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        raise Echec("6", "notes.md n'est pas en UTF-8")
    if not texte.strip():
        raise Echec("6", "notes.md est vide")
    return texte


def _bloc_numeros(texte):
    """Le bloc qui suit la ligne « ### <TITRE_NUMEROS> » du CHANGELOG, jusqu'au titre « ## … » suivant exclu ; None
    sans cette ligne avant un tel titre, ou si le bloc est vide."""
    lignes = texte.splitlines()
    try:
        debut = lignes.index(f"### {TITRE_NUMEROS}")
    except ValueError:
        return None
    bloc = []
    for ligne in lignes[debut + 1:]:
        if ligne.startswith("## "):
            break
        bloc.append(ligne)
    else:
        return None
    return "\n".join(bloc).strip() or None


def _controle_numeros(deps, m, notes):
    source = _bloc_numeros(_changelog(deps, m) or "")
    if source is None:
        raise Echec("7", f"le CHANGELOG.md du commit n'a pas de bloc « ### {TITRE_NUMEROS} » avant « ## Unreleased »")
    lignes = notes.splitlines()
    debut = max((i for i, ligne in enumerate(lignes) if ligne == f"## {TITRE_NUMEROS}"), default=None)
    if debut is None:
        raise Echec("7", f"notes.md n'a pas de paragraphe « ## {TITRE_NUMEROS} »")
    if "\n".join(lignes[debut + 1:]).strip() != source:
        raise Echec("7", f"le paragraphe « {TITRE_NUMEROS} » de notes.md n'est pas l'en-tête du CHANGELOG")
    return f"le paragraphe « {TITRE_NUMEROS} » reprend l'en-tête du CHANGELOG"


def controles(deps, branche, brut, lignes):
    """Les sept contrôles dans l'ordre ; une ligne par contrôle exécuté ajoutée à `lignes` ; Echec au premier défaut.
    Rend (manifeste, essai)."""
    def ligne(n, etat, msg):
        lignes.append(f"{n}. {etat} - {msg}")

    try:
        m, essai = _manifeste(brut, branche)
        ligne(1, "OK", f"branche {branche}, tag {m['tag']}")
        ligne(2, "OK", _controle_commit(deps, m, essai))
        ligne(3, "OK", _controle_changelog(deps, m))
        ligne(4, "OK", _controle_tag(deps, m))
        ligne(5, "OK", _controle_fichiers(deps, m))
        notes = _notes(deps)
        ligne(6, "OK", "notes.md n'est pas vide")
        ligne(7, "OK", _controle_numeros(deps, m, notes))
    except Echec as e:
        ligne(e.quoi, "ÉCHEC", deps.scrub(e.message))
        raise
    return m, essai


# ── la publication ────────────────────────────────────────────────────────────────────────────

def _tag_sur(deps, tag):
    """Le sha du commit que vise le tag (suit un tag annoté)."""
    _, ref = _appel(deps, "relecture", "GET", f"/repos/{deps.depot}/git/ref/tags/{tag}", ok=(200,))
    obj = (ref or {}).get("object") or {}
    if obj.get("type") == "tag":
        _, t = _appel(deps, "relecture", "GET", f"/repos/{deps.depot}/git/tags/{obj.get('sha')}", ok=(200,))
        obj = (t or {}).get("object") or {}
    return obj.get("sha")


def publier(deps, branche, m, etat):
    """Les cinq étapes. `etat` dit à l'appelant ce qu'il reste à nettoyer : {'brouillon': id, 'publiee': bool}."""
    depot, tag, c = deps.depot, m["tag"], m["commit"]
    notes = (deps.racine / DOSSIER / "notes.md").read_text(encoding="utf-8")
    _, rel = _appel(deps, "étape 1 (brouillon)", "POST", f"/repos/{depot}/releases",
                    corps={"tag_name": tag, "target_commitish": c, "name": m["title"], "body": notes,
                           "draft": True, "prerelease": False})
    rid = (rel or {}).get("id")
    if not rid:
        raise Echec("étape 1 (brouillon)", "la réponse ne porte pas d'identifiant de release")
    etat["brouillon"] = rid
    haut = (rel.get("upload_url") or "").split("{")[0] or f"https://uploads.github.com/repos/{depot}/releases/{rid}/assets"
    for a in m["assets"]:
        _appel(deps, f"étape 2 (téléversement de {a['name']})", "POST", f"{haut}?name={urllib.parse.quote(a['name'])}",
               fichier=deps.joints.get(a["name"]) or deps.racine / DOSSIER / "assets" / a["name"])
    _, lst = _appel(deps, "étape 2 (relecture des fichiers)", "GET", f"/repos/{depot}/releases/{rid}/assets?per_page=100",
                    ok=(200,))
    vus = sorted((x.get("name"), x.get("size")) for x in (lst or []))
    voulus = sorted((a["name"], a["size"]) for a in m["assets"])
    if vus != voulus:
        raise Echec("étape 2 (relecture des fichiers)", f"fichiers du brouillon {vus} ≠ manifeste {voulus}")
    _appel(deps, "étape 3 (publication)", "PATCH", f"/repos/{depot}/releases/{rid}",
           corps={"draft": False, "make_latest": "true"})
    etat["publiee"] = True
    _, rel = _appel(deps, "étape 4 (relecture de la release)", "GET", f"/repos/{depot}/releases/tags/{tag}", ok=(200,))
    if not isinstance(rel, dict) or rel.get("draft") or rel.get("tag_name") != tag:
        raise Echec("étape 4 (relecture de la release)", "la release n'est pas publiée sous le tag")
    sha = _tag_sur(deps, tag)
    if sha != c:
        raise Echec("étape 4 (relecture de la release)", f"le tag {tag} vise {sha}, pas {c}")
    p = deps.git.run("push", "origin", "--delete", branche, check=False)
    if p.returncode != 0:
        raise Echec("étape 5 (suppression de la branche)", deps.scrub((p.stderr or p.stdout).strip()))


def _pousser(deps, branche, nom, texte, message):
    """Committe .release/<nom> (auteur : le robot) et le pousse sur la branche ; un échec se dit au journal."""
    try:
        (deps.racine / DOSSIER).mkdir(exist_ok=True)
        (deps.racine / DOSSIER / nom).write_text(deps.scrub(texte), encoding="utf-8", newline="\n")
        g = deps.git
        g.run("add", "-f", "--", f"{DOSSIER}/{nom}")
        g.run("-c", f"user.name={BOT_NOM}", "-c", f"user.email={BOT_MAIL}", "commit", "-q", "-m", message)
        g.run("push", "origin", f"HEAD:refs/heads/{branche}")
    except Exception as e:
        deps.log(f"{nom} n'a pas pu être poussé sur {branche} : {e}")


def _nettoyer_brouillon(deps, rid):
    """Supprime la release `rid` seulement si elle se relit encore brouillon : une publication qui a expiré côté client a
    pu aboutir chez GitHub, et une release publique ne se supprime jamais. Rend la phrase du compte rendu."""
    try:
        _, rel = _appel(deps, "relecture avant nettoyage", "GET", f"/repos/{deps.depot}/releases/{rid}", ok=(200,))
    except Echec as e:
        return f"Le brouillon n'a pas pu être relu ; rien n'est supprimé : {deps.scrub(e.message)}"
    if not isinstance(rel, dict) or rel.get("draft") is not True:
        return "La release s'est relue publiée (ou illisible) : elle reste telle quelle, rien n'est supprimé."
    try:
        _appel(deps, "suppression du brouillon", "DELETE", f"/repos/{deps.depot}/releases/{rid}")
        return "Le brouillon de release a été supprimé."
    except Echec as e:
        return f"Le brouillon de release n'a pas pu être supprimé : {deps.scrub(e.message)}"


def run(deps, branche):
    """Code de sortie : 0 ou 1. Les fichiers joints sont supprimés à la fin, réussite ou échec."""
    try:
        return _run(deps, branche)
    finally:
        deps.nettoyer()


def _run(deps, branche):
    manifeste = deps.racine / DOSSIER / "manifest.json"
    if not manifeste.is_file():
        deps.log("En attente du manifeste (.release/manifest.json) : rien à faire.")
        return 0
    lignes, etat = [], {}
    essai = branche.startswith("release/essai-")
    try:
        try:
            brut = manifeste.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            brut = ""
        m, essai = controles(deps, branche, brut, lignes)
        for ligne in lignes:
            deps.log(ligne)
        if essai:
            _pousser(deps, branche, "CHECK.md", "\n".join(lignes) + "\n", "Essai de release : tous les contrôles passent")
            return 0
        publier(deps, branche, m, etat)
        deps.log(f"Release {m['tag']} publiée ; branche {branche} supprimée.")
        return 0
    except Echec as e:
        message = deps.scrub(e.message)
        for ligne in lignes:
            deps.log(ligne)
        deps.log(f"ÉCHEC à {e.quoi} : {message}")
        if essai:
            _pousser(deps, branche, "CHECK.md", "\n".join(lignes) + "\n", "Essai de release : un contrôle échoue")
            return 1
        suite = ""
        if etat.get("brouillon") and not etat.get("publiee"):
            suite = _nettoyer_brouillon(deps, etat["brouillon"])
        elif etat.get("publiee"):
            suite = "La release était déjà publiée ; elle reste telle quelle."
        texte = (f"# Release en échec\n\n- Contrôle ou étape : {e.quoi}\n- Message : {message}\n"
                 + (f"- {suite}\n" if suite else "") + f"- Heure (UTC) : {deps.utc()}\n")
        _pousser(deps, branche, "FAILED.md", texte, "Release en échec : voir .release/FAILED.md")
        return 1


def main():
    jeton = os.environ.get("GITHUB_TOKEN", "")
    deps = Deps(Git(os.getcwd()), Api(jeton, os.environ.get("GITHUB_API_URL", API_DEFAUT)),
                os.environ["GITHUB_REPOSITORY"], jeton)
    return run(deps, os.environ["GITHUB_REF_NAME"])


if __name__ == "__main__":
    sys.exit(main())
