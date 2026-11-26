"""Tests de depot-app/outils/release.py, l'action de release : un vrai git (dépôt temporaire et « origin » nu), une API
simulée, aucun accès au réseau.

Lancement, depuis la racine du dépôt :
    python3 -B -m unittest discover -s modeles/tests -t .
"""
import contextlib
import hashlib
import io
import json
import shutil
import subprocess
import tempfile
import unittest
import urllib.request
from pathlib import Path

from .outils_tests import MODELES, charger

SCRIPT = MODELES / "depot-app" / "outils" / "release.py"
WORKFLOW = MODELES / "depot-app" / ".github" / "workflows" / "release.yml"
DEPOT = "proprietaire/outil"
JETON = "ghs_JETONSECRET0123456789"
TAG = "X-V1.7.0"
TITRE = f"{TAG} — 16 novembre 2026"
NUMEROS = "Chaque version est une release GitHub, au tag `X-V<majeure>.<mineure>.<correctif>`.\n\n- **Majeure** : une refonte."
CHANGELOG = (f"# Changelog\n\nCe qui change.\n\n### Numéros de version\n\n{NUMEROS}\n\n## Unreleased\n\n"
             f"## {TAG} — 16 novembre 2026\n\n- x\n")
NOTES = f"Le texte de la release\n\n## Numéros de version\n\n{NUMEROS}\n"
DONNEES = b"PK\x03\x04 des octets"


def git(cwd, *args):
    p = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=str(cwd),
                       capture_output=True, text=True, encoding="utf-8")
    assert p.returncode == 0, p.stderr
    return p.stdout.strip()


class FausseApi:
    def __init__(self):
        self.appels, self.corps, self.releases, self.tags, self.fichiers = [], [], {}, {}, {}
        self.panne, self.suivant = {}, 100  # panne : (méthode, morceau du chemin) -> (statut, objet)

    @property
    def ecritures(self):
        return [a for a in self.appels if a[0] != "GET"]

    def request(self, methode, chemin, corps=None, fichier=None):
        self.appels.append((methode, chemin))
        for (m, morceau), reponse in self.panne.items():
            if m == methode and morceau in chemin:
                return reponse
        base = f"/repos/{DEPOT}"
        if methode == "GET" and chemin.startswith(f"{base}/git/ref/tags/"):
            t = chemin.rsplit("/", 1)[1]
            return (200, {"object": {"type": "commit", "sha": self.tags[t]}}) if t in self.tags else (404, None)
        if methode == "GET" and chemin.startswith(f"{base}/releases?"):
            return 200, [dict(r) for r in self.releases.values()]
        if methode == "POST" and chemin == f"{base}/releases":
            self.corps.append(corps)
            self.suivant += 1
            self.releases[self.suivant] = dict(corps, id=self.suivant,
                                               upload_url=f"https://uploads.github.com{base}/releases/{self.suivant}/assets{{?name}}")
            self.fichiers[self.suivant] = []
            return 201, self.releases[self.suivant]
        if methode == "POST" and chemin.startswith("https://uploads.github.com/"):
            rid = int(chemin.split("/releases/")[1].split("/")[0])
            self.fichiers[rid].append({"name": chemin.split("name=")[1], "size": Path(fichier).stat().st_size})
            return 201, {}
        if methode == "GET" and "/assets" in chemin:
            return 200, self.fichiers[int(chemin.split("/releases/")[1].split("/")[0])]
        if methode == "PATCH":
            r = self.releases[int(chemin.rsplit("/", 1)[1])]
            r.update(corps)
            self.tags[r["tag_name"]] = r["target_commitish"]
            return 200, r
        if methode == "GET" and chemin.startswith(f"{base}/releases/tags/"):
            t = chemin.rsplit("/", 1)[1]
            return next(((200, r) for r in self.releases.values() if r["tag_name"] == t and not r["draft"]), (404, None))
        if methode == "GET" and chemin.startswith(f"{base}/releases/") and chemin.rsplit("/", 1)[1].isdigit():
            r = self.releases.get(int(chemin.rsplit("/", 1)[1]))
            return (200, dict(r)) if r else (404, None)
        if methode == "DELETE":
            del self.releases[int(chemin.rsplit("/", 1)[1])]
            return 204, None
        raise AssertionError(f"appel inattendu {methode} {chemin}")


class CasRelease(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = charger(SCRIPT, "release_pour_tests")

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="release-"))
        self.addCleanup(shutil.rmtree, self.dossier, True)
        vrai = urllib.request.urlopen

        def interdit(*a, **k):
            raise AssertionError("accès au réseau dans un test")
        urllib.request.urlopen = interdit
        self.addCleanup(setattr, urllib.request, "urlopen", vrai)

    def monter(self, branche=f"release/{TAG}", tag=TAG, changelog=CHANGELOG, notes=NOTES, fichiers=None,
               manifeste=True, retouche=None, main_avance=False, hors_release=False, en_trop=None):
        """Un origin nu, un commit C sur main, la branche de release, puis le clone de l'action sur sa tête."""
        origin, w = self.dossier / "origin.git", self.dossier / "travail"
        git(self.dossier, "init", "-q", "--bare", "-b", "main", str(origin))
        git(self.dossier, "clone", "-q", str(origin), str(w))
        git(w, "checkout", "-q", "-b", "main")
        (w / "CHANGELOG.md").write_text(changelog, encoding="utf-8")
        git(w, "add", "CHANGELOG.md")
        git(w, "commit", "-q", "-m", "C")
        c = git(w, "rev-parse", "HEAD")
        git(w, "push", "-q", "origin", "main")
        git(w, "checkout", "-q", "-b", branche)
        rel = w / ".release"
        (rel / "assets").mkdir(parents=True)
        (rel / "notes.md").write_text(notes, encoding="utf-8")
        liste = []
        for nom, data in (fichiers if fichiers is not None else {"outil_a.zip": DONNEES, "outil_b.zip": DONNEES + b"2"}).items():
            (rel / "assets" / nom).write_bytes(data)
            nom_manifeste = nom.rsplit(".part", 1)[0] if ".part" in nom else nom
            if not any(x["name"] == nom_manifeste for x in liste):
                liste.append({"name": nom_manifeste, "size": 0, "sha256": ""})
        for x in liste:  # taille et sha256 du fichier entier (joint s'il est en morceaux)
            morceaux = sorted(p for p in (rel / "assets").iterdir() if p.name.startswith(x["name"]))
            data = b"".join(p.read_bytes() for p in morceaux)
            x["size"], x["sha256"] = len(data), hashlib.sha256(data).hexdigest()
        if en_trop:
            (rel / "assets" / en_trop).write_bytes(b"x")
        m = {"tag": tag, "title": TITRE, "commit": c, "assets": liste}
        if retouche:
            retouche(m)
        if manifeste:
            (rel / "manifest.json").write_text(json.dumps(m), encoding="utf-8")
        if hors_release:
            (w / "LISEZ_MOI.md").write_text("intrus", encoding="utf-8")
        git(w, "add", "-A")
        git(w, "commit", "-q", "-m", "fichiers de release")
        git(w, "push", "-q", "origin", branche)
        if main_avance:
            git(w, "checkout", "-q", "main")
            (w / "CHANGELOG.md").write_text(changelog + "\nplus\n", encoding="utf-8")
            git(w, "commit", "-q", "-am", "plus tard")
            git(w, "push", "-q", "origin", "main")
        action = self.dossier / "action"
        git(self.dossier, "clone", "-q", str(origin), str(action))
        git(action, "checkout", "-q", "--detach", f"origin/{branche}")
        self.api, self.origin, self.c, self.branche = FausseApi(), origin, c, branche
        self.deps = self.r.Deps(self.r.Git(action), self.api, DEPOT, JETON, now=lambda: 1795000000)

    def lancer(self):
        """Lance l'action ; son journal va dans self.journal, pas à l'écran."""
        tampon = io.StringIO()
        with contextlib.redirect_stdout(tampon):
            code = self.r.run(self.deps, self.branche)
        self.journal = tampon.getvalue()
        return code

    def sur_origin(self, chemin):
        p = subprocess.run(["git", "show", f"{self.branche}:{chemin}"], cwd=str(self.origin), capture_output=True,
                           text=True, encoding="utf-8")
        return p.stdout if p.returncode == 0 else None

    def branches(self):
        return git(self.origin, "branch", "--format=%(refname:short)").split()


class TestPublication(CasRelease):
    def test_publication_reussie_dans_l_ordre(self):
        self.monter()
        self.assertEqual(self.lancer(), 0)
        base = f"/repos/{DEPOT}"
        haut = f"https://uploads.github.com{base}/releases/101/assets?name="
        self.assertEqual(self.api.appels, [
            ("GET", f"{base}/git/ref/tags/{TAG}"), ("GET", f"{base}/releases?per_page=100&page=1"),
            ("POST", f"{base}/releases"), ("POST", haut + "outil_a.zip"), ("POST", haut + "outil_b.zip"),
            ("GET", f"{base}/releases/101/assets?per_page=100"), ("PATCH", f"{base}/releases/101"),
            ("GET", f"{base}/releases/tags/{TAG}"), ("GET", f"{base}/git/ref/tags/{TAG}")])
        self.assertEqual(self.api.corps[0], {"tag_name": TAG, "target_commitish": self.c, "name": TITRE, "body": NOTES,
                                             "draft": True, "prerelease": False})
        self.assertEqual(self.api.tags[TAG], self.c)
        self.assertNotIn(self.branche, self.branches())

    def test_sans_manifeste_aucun_appel(self):
        self.monter(manifeste=False)
        self.assertEqual(self.lancer(), 0)
        self.assertEqual(self.api.appels, [])
        self.assertIn(self.branche, self.branches())

    def test_un_fichier_en_trois_morceaux_est_joint_puis_televerse(self):
        self.monter(fichiers={"gros.zip.part001": b"aaa", "gros.zip.part002": b"bbb", "gros.zip.part003": b"c"})
        self.assertEqual(self.lancer(), 0)
        self.assertEqual(self.api.fichiers[101], [{"name": "gros.zip", "size": 7}])
        self.assertEqual(self.deps.joints, {}, "les fichiers joints sont supprimés à la fin")


class TestControles(CasRelease):
    def test_chaque_controle_en_defaut_n_ecrit_rien_et_pousse_failed(self):
        def autre_tag(m):
            m["tag"] = "X-V1.8.0"

        def cle_en_trop(m):
            m["autre"] = 1

        cas = [("1", {"retouche": autre_tag}), ("1", {"retouche": cle_en_trop}), ("1", {"branche": "release/autre"}),
               ("2", {"hors_release": True}), ("2", {"main_avance": True}),
               ("3", {"changelog": "# Changelog\n\n### Numéros de version\n\nx\n\n## Unreleased\n"}),
               ("5", {"en_trop": "intrus.zip"}), ("5", {"fichiers": {"mauvais nom.zip": DONNEES}}),
               ("6", {"notes": "  \n"}), ("7", {"notes": "Le texte, sans le paragraphe\n"}),
               ("7", {"notes": NOTES.replace("refonte", "réécriture")})]
        for controle, options in cas:
            with self.subTest(controle=controle, options=sorted(options)):
                shutil.rmtree(self.dossier)
                self.dossier.mkdir()
                self.monter(**options)
                self.assertEqual(self.lancer(), 1)
                self.assertEqual(self.api.ecritures, [])
                echec = self.sur_origin(".release/FAILED.md")
                self.assertIsNotNone(echec)
                self.assertIn(f"Contrôle ou étape : {controle}\n", echec)
                self.assertIn(self.branche, self.branches())

    def test_un_prefixe_qui_n_est_pas_en_majuscules_est_refuse(self):
        self.monter()
        avant = self.r.PREFIXE
        self.addCleanup(setattr, self.r, "PREFIXE", avant)
        self.r.PREFIXE = "x2"
        self.assertEqual(self.lancer(), 1)
        self.assertEqual(self.api.ecritures, [])
        self.assertIn("majuscules seules", self.sur_origin(".release/FAILED.md"))

    def test_controle_4_un_tag_ou_un_brouillon_existe_deja(self):
        self.monter()
        self.api.tags[TAG] = "a" * 40
        self.assertEqual(self.lancer(), 1)
        self.assertEqual(self.api.ecritures, [])
        self.assertIn("Contrôle ou étape : 4", self.sur_origin(".release/FAILED.md"))

    def test_televersement_en_echec_le_brouillon_est_supprime(self):
        self.monter()
        self.api.panne[("POST", "outil_b.zip")] = (500, {"message": "panne"})
        self.assertEqual(self.lancer(), 1)
        self.assertEqual(self.api.releases, {})
        self.assertIn(("DELETE", f"/repos/{DEPOT}/releases/101"), self.api.appels)
        self.assertIn("Le brouillon de release a été supprimé.", self.sur_origin(".release/FAILED.md"))


    def test_publication_expiree_mais_aboutie_la_release_n_est_pas_supprimee(self):
        """Le PATCH de publication échoue côté client, mais GitHub a publié : la relecture le voit, rien n'est supprimé."""
        self.monter()
        vrai = self.api.request

        def expire(methode, chemin, corps=None, fichier=None):
            if methode == "PATCH":
                vrai(methode, chemin, corps=corps, fichier=fichier)
                raise TimeoutError("délai dépassé")
            return vrai(methode, chemin, corps=corps, fichier=fichier)
        self.api.request = expire
        self.assertEqual(self.lancer(), 1)
        self.assertNotIn("DELETE", [a[0] for a in self.api.appels])
        self.assertIn(101, self.api.releases)
        self.assertFalse(self.api.releases[101]["draft"])
        self.assertIn("rien n'est supprimé", self.sur_origin(".release/FAILED.md"))


class TestEssai(CasRelease):
    def test_un_essai_rejoue_les_controles_sans_rien_creer(self):
        self.monter(branche="release/essai-premier", main_avance=True)
        self.assertEqual(self.lancer(), 0)
        self.assertEqual(self.api.ecritures, [])
        verifie = self.sur_origin(".release/CHECK.md")
        self.assertEqual([ligne.split(" - ")[0] for ligne in verifie.splitlines()], [f"{n}. OK" for n in range(1, 8)])
        self.assertIn("la tête de main : non", verifie)
        self.assertIn(self.branche, self.branches())


class TestJeton(CasRelease):
    def test_le_jeton_ne_s_ecrit_jamais(self):
        self.monter()
        self.api.panne[("GET", "/releases?")] = (500, {"message": f"refus pour {JETON}"})
        self.assertEqual(self.lancer(), 1)
        self.assertIn("ÉCHEC à 4", self.journal)
        self.assertNotIn(JETON, self.journal)
        self.assertNotIn(JETON, self.sur_origin(".release/FAILED.md"))
        self.assertIn("***", self.sur_origin(".release/FAILED.md"))


class TestWorkflow(unittest.TestCase):
    def test_le_workflow_ne_demande_que_contents_write_et_lance_le_script(self):
        texte = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("      - 'release/**'\n", texte)
        self.assertIn("permissions:\n  contents: write\n\n", texte)
        self.assertIn("run: python3 -B outils/release.py\n", texte)
        self.assertIn("fetch-depth: 0", texte)


if __name__ == "__main__":
    unittest.main()
