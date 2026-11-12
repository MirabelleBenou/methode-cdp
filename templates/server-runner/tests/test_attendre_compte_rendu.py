"""L'attente bornée du compte rendu (attendre_compte_rendu.sh) : le code de sortie dit le statut.

Un faux `gh` posé en tête du PATH rend le contenu d'un fichier (ou échoue, comme un compte rendu absent) ; aucun test
ne touche au réseau. Le délai est de 0 seconde quand le test ne veut pas attendre.
"""

import os
import subprocess
import unittest

from outils import RACINE, dossier_temporaire, ecrire, lire

SCRIPT = os.path.join(RACINE, "attendre_compte_rendu.sh")
ID = "2026-03-15-07"

# Le faux gh : chaque appel est noté dans appels.txt ; la réponse est la première ligne non lue de reponses/ (un
# fichier par appel, 1, 2, 3…), le dernier fichier se répète ; sans aucun fichier, l'appel échoue (le compte rendu
# n'existe pas, comme un 404).
FAUX_GH = """#!/bin/sh
d=$(dirname "$0")
echo "$@" >> "$d/appels.txt"
n=$(wc -l < "$d/appels.txt" | tr -d ' ')
f="$d/reponses/$n"
[ -f "$f" ] || f=$(ls "$d"/reponses/* 2>/dev/null | sort -V | tail -n 1)
[ -n "$f" ] && [ -f "$f" ] || exit 1
cat "$f"
"""


class CasAttente(unittest.TestCase):
    def setUp(self):
        self.dossier = dossier_temporaire(self, "attente-")
        ecrire(os.path.join(self.dossier, "gh"), FAUX_GH, executable=True)

    def reponses(self, *textes):
        for i, texte in enumerate(textes, 1):
            ecrire(os.path.join(self.dossier, "reponses", str(i)), texte)

    def appels(self):
        chemin = os.path.join(self.dossier, "appels.txt")
        return lire(chemin).splitlines() if os.path.exists(chemin) else []

    def attendre(self, *arguments, **variables):
        env = {"PATH": self.dossier + os.pathsep + os.environ["PATH"], "HOME": self.dossier,
               "PROPRIETAIRE": "mon-compte-essai", "DEPOT_ORDRES": "essai-ordres", "INTERVALLE": "1"}
        env.update(variables)
        return subprocess.run(["sh", SCRIPT, *arguments], capture_output=True, text=True, encoding="utf-8", env=env,
                              timeout=60)


class TestCodesDeSortie(CasAttente):
    def test_reussi_rend_0_et_imprime_le_compte_rendu(self):
        self.reponses("Statut : réussi\n\n# Compte rendu\nv1.2.3 servie\n")
        sortie = self.attendre(ID, "0")
        self.assertEqual(sortie.returncode, 0, sortie.stderr)
        self.assertIn("Statut : réussi", sortie.stdout)
        self.assertIn("v1.2.3 servie", sortie.stdout)

    def test_refuse_echec_et_interrompu_rendent_1(self):
        for statut in ("refusé", "échec, revenu", "échec, file arrêtée", "interrompu"):
            with self.subTest(statut):
                self.reponses(f"Statut : {statut}\n\nla raison\n")
                sortie = self.attendre(ID, "0")
                self.assertEqual(sortie.returncode, 1, sortie.stdout + sortie.stderr)
                self.assertIn(f"Statut : {statut}", sortie.stdout)

    def test_aucun_compte_rendu_au_delai_rend_2(self):
        sortie = self.attendre(ID, "0")
        self.assertEqual(sortie.returncode, 2, sortie.stdout + sortie.stderr)
        self.assertIn(f"aucun compte rendu pour {ID} après 0 s", sortie.stdout)

    def test_encore_en_cours_au_delai_rend_3_et_dit_de_relancer(self):
        self.reponses("Statut : en cours\n\nétape 2 sur 5\n")
        sortie = self.attendre(ID, "0")
        self.assertEqual(sortie.returncode, 3, sortie.stdout + sortie.stderr)
        self.assertIn("étape 2 sur 5", sortie.stdout)
        self.assertIn("relancer l'attente", sortie.stdout)

    def test_l_attente_continue_tant_que_le_statut_est_en_cours_puis_rend_le_statut_final(self):
        self.reponses("Statut : en cours\n", "Statut : en cours\n", "Statut : réussi\n")
        sortie = self.attendre(ID, "30")
        self.assertEqual(sortie.returncode, 0, sortie.stdout + sortie.stderr)
        self.assertEqual(len(self.appels()), 3)

    def test_un_compte_rendu_qui_apparait_apres_un_echec_de_lecture_est_attendu(self):
        self.reponses("", "Statut : refusé\n")        # le premier appel ne rend rien, comme un fichier pas encore poussé
        sortie = self.attendre(ID, "30")
        self.assertEqual(sortie.returncode, 1, sortie.stdout + sortie.stderr)
        self.assertEqual(len(self.appels()), 2)


class TestAppel(CasAttente):
    def test_le_proprietaire_et_le_depot_viennent_des_variables(self):
        self.reponses("Statut : réussi\n")
        self.assertEqual(self.attendre(ID, "0").returncode, 0)
        self.assertEqual(len(self.appels()), 1)
        self.assertIn(f"api repos/mon-compte-essai/essai-ordres/contents/resultats/{ID}.md", self.appels()[0])
        self.assertIn("Accept: application/vnd.github.raw", self.appels()[0])

    def test_les_valeurs_d_exemple_sont_refusees_sans_appeler_gh(self):
        self.reponses("Statut : réussi\n")
        env = {"PATH": self.dossier + os.pathsep + os.environ["PATH"], "HOME": self.dossier}
        sortie = subprocess.run(["sh", SCRIPT, ID, "0"], capture_output=True, text=True, encoding="utf-8", env=env)
        self.assertEqual(sortie.returncode, 2, sortie.stdout + sortie.stderr)
        self.assertIn("valeurs d'exemple", sortie.stderr)
        self.assertEqual(self.appels(), [])

    def test_un_identifiant_ou_un_delai_invalide_rend_2_sans_appeler_gh(self):
        self.reponses("Statut : réussi\n")
        for arguments in (("2026-3-15-7",), ("../etc/passwd",), (ID, "vite"), (ID, "-5")):
            with self.subTest(arguments):
                self.assertEqual(self.attendre(*arguments).returncode, 2)
        self.assertEqual(self.appels(), [])

    def test_sans_identifiant_l_appel_echoue(self):
        sortie = self.attendre()
        self.assertNotEqual(sortie.returncode, 0)
        self.assertIn("usage", sortie.stderr)

    def test_le_script_est_une_syntaxe_sh_valide_et_ne_nomme_qu_un_modele(self):
        self.assertEqual(subprocess.run(["sh", "-n", SCRIPT]).returncode, 0)
        texte = lire(SCRIPT)
        self.assertIn("PROPRIETAIRE=", texte)
        self.assertIn("DEPOT_ORDRES=", texte)
        self.assertNotIn("github.com/", texte)


if __name__ == "__main__":
    unittest.main()
