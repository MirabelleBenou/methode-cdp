"""La pose d'un ordre (poser_ordre.sh) : le numéro suivant du jour, jamais un ordre écrasé, un seul ajout par commit.

Tout se joue sur un faux dépôt nu local, dans un dossier temporaire : DEPOT_ORDRES_URL est toujours posée vers lui (ou
vers un chemin inexistant) ; aucun test ne touche au réseau ni à un vrai dépôt.
"""

import json
import os
import shutil
import stat
import subprocess
import unittest

from outils import RACINE, dossier_temporaire, ecrire

SCRIPT = os.path.join(RACINE, "poser_ordre.sh")
DATE = "2026-03-15"
ATTRIBUTION = "Co-Authored-By: Testeur <test@example.invalid>"
ORDRE = {"id": "@ID@", "action": "deployer-application", "demande_par": "CdP essai — lot v1.2"}
ENV_GIT = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "GIT_AUTHOR_NAME": "f",
           "GIT_AUTHOR_EMAIL": "f@example.invalid", "GIT_COMMITTER_NAME": "f", "GIT_COMMITTER_EMAIL": "f@example.invalid"}


def git(*args, cwd=None, check=True):
    return subprocess.run(["git", *args], cwd=cwd, env={**os.environ, **ENV_GIT}, check=check, capture_output=True,
                          text=True)


class CasPose(unittest.TestCase):
    def setUp(self):
        self.racine = dossier_temporaire(self, "pose-")
        self.depot = os.path.join(self.racine, "ordres.git")
        git("init", "--bare", "-q", "-b", "main", self.depot)
        self.tmp = os.path.join(self.racine, "tmp")  # TMPDIR du script : vide après chaque passage
        os.mkdir(self.tmp)

    def garnir(self, fichiers):
        clone = os.path.join(self.racine, "garnissage")
        shutil.rmtree(clone, ignore_errors=True)
        git("clone", "-q", self.depot, clone)
        git("checkout", "-q", "-B", "main", cwd=clone)
        for chemin, contenu in fichiers.items():
            ecrire(os.path.join(clone, chemin), contenu)
            git("add", "--", chemin, cwd=clone)
        git("commit", "-q", "-m", "garnissage", cwd=clone)
        git("push", "-q", "origin", "main", cwd=clone)

    def tete(self):
        return git("rev-parse", "--verify", "-q", "refs/heads/main", cwd=self.depot, check=False).stdout.strip() or None

    def montrer(self, chemin):
        return git("show", "main:" + chemin, cwd=self.depot).stdout

    def ordres(self):
        sortie = git("ls-tree", "--name-only", "main", "ordres/", cwd=self.depot, check=False).stdout
        return sorted(ligne[len("ordres/"):] for ligne in sortie.splitlines())

    def ordre(self, contenu=None):
        chemin = os.path.join(self.racine, "ordre.json")
        ecrire(chemin, json.dumps(ORDRE, ensure_ascii=False) if contenu is None else contenu)
        return chemin

    def poser(self, ordre, **variables):
        env = {k: v for k, v in os.environ.items() if k not in ("ATTRIBUTION", "DEPOT_ORDRES_URL", "DATE_ORDRE")}
        env.update({"DEPOT_ORDRES_URL": self.depot, "DATE_ORDRE": DATE, "ATTRIBUTION": ATTRIBUTION, "TMPDIR": self.tmp,
                    "HOME": self.racine, **{k: v for k, v in ENV_GIT.items() if k.startswith("GIT_CONFIG")}})
        for cle, valeur in variables.items():
            if valeur is None:
                env.pop(cle, None)
            else:
                env[cle] = valeur
        return subprocess.run(["sh", SCRIPT, ordre], cwd=self.racine, env=env, capture_output=True, text=True,
                              encoding="utf-8", timeout=120)

    def assert_aucun_clone(self):
        self.assertEqual(os.listdir(self.tmp), [], "le clone jetable doit avoir disparu")


class TestNumero(CasPose):
    def test_premier_ordre_du_jour(self):
        self.garnir({"LISEZ_MOI.md": "x\n"})
        sortie = self.poser(self.ordre())
        self.assertEqual(sortie.returncode, 0, sortie.stderr)
        self.assertEqual(sortie.stdout.splitlines()[-1], f"{DATE}-01")
        self.assertEqual(json.loads(self.montrer(f"ordres/{DATE}-01.json")), dict(ORDRE, id=f"{DATE}-01"))
        self.assert_aucun_clone()

    def test_prend_le_numero_suivant_du_jour_et_laisse_les_autres_a_l_octet(self):
        anciens = {f"ordres/{DATE}-01.json": '{"id": "a"}\n', f"ordres/{DATE}-02.json": '{"id": "b"}\n',
                   "ordres/2026-03-14-07.json": '{"id": "c"}\n'}
        self.garnir(anciens)
        sortie = self.poser(self.ordre())
        self.assertEqual(sortie.returncode, 0, sortie.stderr)
        self.assertEqual(sortie.stdout.splitlines()[-1], f"{DATE}-03")
        for chemin, contenu in anciens.items():
            self.assertEqual(self.montrer(chemin), contenu, chemin)
        self.assertEqual(self.ordres(), ["2026-03-14-07.json", f"{DATE}-01.json", f"{DATE}-02.json", f"{DATE}-03.json"])

    def test_deux_poses_de_suite_ne_se_marchent_pas_dessus(self):
        self.garnir({"LISEZ_MOI.md": "x\n"})
        self.assertEqual(self.poser(self.ordre()).returncode, 0)
        self.assertEqual(self.poser(self.ordre()).stdout.splitlines()[-1], f"{DATE}-02")

    def test_le_commit_n_est_qu_un_ajout_et_porte_l_attribution(self):
        self.garnir({"LISEZ_MOI.md": "x\n"})
        self.poser(self.ordre())
        statut = git("show", "--name-status", "--format=%B", "main", cwd=self.depot).stdout
        self.assertIn(f"A\tordres/{DATE}-01.json", statut)
        self.assertIn(ATTRIBUTION, statut)
        self.assertEqual(git("diff", "--name-status", "main~1", "main", cwd=self.depot).stdout.strip(),
                         f"A\tordres/{DATE}-01.json")


class TestJamaisEcrase(CasPose):
    def test_un_fichier_deja_la_au_numero_pris_rend_4_sans_commit(self):
        """Un mkdir qui glisse le fichier du numéro pris juste avant l'écriture : le script refuse d'écrire dessus."""
        self.garnir({"LISEZ_MOI.md": "x\n"})
        avant = self.tete()
        vrai = shutil.which("mkdir")
        cale = os.path.join(self.racine, "cale")
        ecrire(os.path.join(cale, "mkdir"), f'#!/bin/sh\n"{vrai}" "$@" || exit $?\n'
               f'case "$2" in */ordres) echo "intrus" > "$2/{DATE}-01.json";; esac\n', executable=True)
        sortie = self.poser(self.ordre(), PATH=cale + os.pathsep + os.environ["PATH"])
        self.assertEqual(sortie.returncode, 4, sortie.stderr)
        self.assertIn("jamais écrasé", sortie.stderr)
        self.assertEqual(self.tete(), avant)
        self.assert_aucun_clone()

    def test_push_refuse_un_autre_ordre_passe_entre_temps_numero_suivant(self):
        """Le premier push est refusé et un autre ordre prend le 01 : le script reprend dans un clone neuf, au 02."""
        self.garnir({"LISEZ_MOI.md": "x\n"})
        compteur = os.path.join(self.depot, "compteur")
        ecrire(compteur, "0")
        crochet = os.path.join(self.depot, "hooks", "pre-receive")
        ecrire(crochet, f"""#!/bin/sh
n=$(( $(cat "{compteur}") + 1 )); echo "$n" > "{compteur}"
if [ "$n" -eq 1 ]; then
    unset GIT_QUARANTINE_PATH GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES
    export GIT_DIR="{self.depot}" GIT_INDEX_FILE="{self.depot}/index_autre"
    export GIT_AUTHOR_NAME=a GIT_AUTHOR_EMAIL=a@example.invalid GIT_COMMITTER_NAME=a GIT_COMMITTER_EMAIL=a@example.invalid
    parent=$(git rev-parse refs/heads/main); git read-tree "$parent"
    blob=$(printf '{{"id": "autre"}}\\n' | git hash-object -w --stdin)
    git update-index --add --cacheinfo 100644,"$blob",ordres/{DATE}-01.json
    c=$(git commit-tree "$(git write-tree)" -p "$parent" -m "ordre d'une autre session")
    git update-ref refs/heads/main "$c"; rm -f "$GIT_INDEX_FILE"
    echo "refus de test" >&2; exit 1
fi
exit 0
""", executable=True)
        os.chmod(crochet, os.stat(crochet).st_mode | stat.S_IXUSR)
        sortie = self.poser(self.ordre())
        self.assertEqual(sortie.returncode, 0, sortie.stderr)
        self.assertEqual(sortie.stdout.splitlines()[-1], f"{DATE}-02")
        self.assertEqual(self.montrer(f"ordres/{DATE}-01.json"), '{"id": "autre"}\n', "l'ordre de l'autre est intact")
        self.assert_aucun_clone()


class TestAccesRefuse(CasPose):
    def test_un_refus_d_acces_403_rend_6_sans_nouvel_essai(self):
        self.garnir({"LISEZ_MOI.md": "x\n"})
        avant = self.tete()
        compteur = os.path.join(self.depot, "compteur")
        ecrire(compteur, "0")
        ecrire(os.path.join(self.depot, "hooks", "pre-receive"),
               f'#!/bin/sh\nn=$(( $(cat "{compteur}") + 1 )); echo "$n" > "{compteur}"\n'
               'echo "Permission to proprietaire/ordres.git denied to session." >&2\nexit 1\n', executable=True)
        sortie = self.poser(self.ordre())
        self.assertEqual(sortie.returncode, 6, sortie.stderr)
        self.assertIn("accès refusé (403)", sortie.stderr)
        with open(compteur) as f:
            self.assertEqual(f.read().strip(), "1", "un seul push : aucun nouvel essai")
        self.assertEqual(self.tete(), avant)
        self.assert_aucun_clone()


class TestRefus(CasPose):
    def test_valeurs_d_exemple_refusees_sans_clone(self):
        sortie = self.poser(self.ordre(), DEPOT_ORDRES_URL=None, PROPRIETAIRE=None, DEPOT_ORDRES=None)
        self.assertEqual(sortie.returncode, 1)
        self.assertIn("valeurs d'exemple", sortie.stderr)
        self.assert_aucun_clone()

    def test_attribution_absente_et_json_invalide_rendent_1(self):
        self.assertEqual(self.poser(self.ordre(), ATTRIBUTION=None).returncode, 1)
        for contenu in ("{pas du json", '{"id": "2026-03-15-01", "action": "x", "demande_par": "y"}',
                        '{"id": "@ID@", "action": "", "demande_par": "y"}'):
            with self.subTest(contenu):
                self.assertEqual(self.poser(self.ordre(contenu)).returncode, 1)
        self.assertIsNone(self.tete())

    def test_clone_impossible_rend_2(self):
        sortie = self.poser(self.ordre(), DEPOT_ORDRES_URL=os.path.join(self.racine, "absent.git"))
        self.assertEqual(sortie.returncode, 2)
        self.assert_aucun_clone()


if __name__ == "__main__":
    unittest.main()
