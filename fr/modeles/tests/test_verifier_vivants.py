"""Tests de verifier_vivants.py : chacun des douze contrôles, une fois OK et une fois en écart ; les appels invalides.

Chaque test bâtit ses fixtures dans un dossier temporaire (voir outils_tests.py) et appelle le script en
ligne de commande ; quelques tests appellent ses fonctions quand c'est plus net.
"""
import re
import unittest

from .outils_tests import (AVERTISSEMENT, ECART, GENERER, NON_DEMANDE, SANS_PYYAML, VERIFIER, CasTemporaire,
                           bloc, charger, lecture_pyyaml, registre, sans_position, yaml)

TABLE_DEUX_DOMAINES = """# Domaines
- domaine: alpha
  cdp: Opus-CdP-Alpha
  checkpoint: CHECKPOINT_ALPHA.md
  file: "## La file"
  modules: module-a
  prefixes: alpha-

- domaine: beta
  cdp: Opus-CdP-Beta
  checkpoint: CHECKPOINT_BETA.md
  file: "## La file"
  modules: module-b
"""


def checkpoint(*cites: str, historique: tuple = ()) -> str:
    """Un checkpoint : une section de file qui cite les id donnés, puis une section d'historique."""
    file = "".join(f"- `{i}` à faire\n" for i in cites)
    suite = "".join(f"- `{i}` fait\n" for i in historique)
    return f"# Checkpoint\n## État\nRien à signaler.\n## La file\n{file}## Historique\n{suite}"


class CasVerifier(CasTemporaire):
    """Une base qui passe les cinq premiers contrôles ; chaque test en change une pièce."""

    def setUp(self):
        super().setUp()
        self.registre = self.ecrire("registre.md", registre(1, 2, 3))
        self.chantiers = self.ecrire("chantiers.yaml", yaml(
            bloc("alpha-1", titre="Premier", statut="a-venir", module="module-a"),
            bloc("alpha-2", titre="Deuxième", statut="recette", module="module-a", version="v1.0.0")))

    def verifier(self, *options, cwd=None):
        return self.lancer(VERIFIER, "--chantiers", self.chantiers, "--registre", self.registre, *options, cwd=cwd)

    def avec_chantiers(self, *blocs: str, **options):
        """Remplace chantiers.yaml par les blocs donnés."""
        self.chantiers = self.ecrire("chantiers.yaml", yaml(*blocs))

    def archives(self, **fichiers) -> str:
        """Un dossier d'archives ; fichiers : nom (sans extension) -> blocs ; rend le chemin du dossier."""
        dossier = self.sous_dossier("archives")
        for nom, blocs in fichiers.items():
            self.ecrire(f"archives/{nom}.yaml", yaml(*blocs, entete="# Chantiers archivés — Essai"))
        return str(dossier)


class TestAppelDeBase(CasVerifier):
    def test_base_sans_option_aucun_ecart(self):
        sortie = self.verifier()
        self.assertEqual(sortie.code, 0, sortie.stdout + sortie.stderr)
        self.assertEqual(sortie.bilan, "VIVANTS · aucun écart")
        for rang in (1, 2, 3, 4, 5, 8):
            self.assertEqual(sortie.verdict(rang), "OK", f"contrôle {rang}")
        self.assertEqual(sortie.compte(1), "3 numéros, R1 à R3")
        self.assertEqual(sortie.compte(2), "aucune réservation en cours")
        self.assertEqual(sortie.compte(3), "2 chantiers")
        self.assertEqual(sortie.compte(4), "1 versions")
        self.assertEqual(sortie.compte(5), "0 en vol")
        self.assertEqual(sortie.compte(8), "0 livrables, 0 ressources, 0 en vol, 0 livrés, 0 trains, 0 en attente")
        self.assertEqual(sortie.verdict(11), "OK", "le contrôle 11 tourne toujours")
        self.assertEqual(sortie.compte(11), "1 fichiers, 12 lignes lues")

    def test_non_demande_quand_une_option_manque(self):
        sortie = self.verifier()
        for rang in (6, 7, 9, 10, 12):
            self.assertEqual(sortie.verdict(rang), NON_DEMANDE, f"contrôle {rang}")
        self.assertEqual(len(sortie.controles) - 1, 12, "douze lignes de contrôle, plus le bilan")

    def test_douze_controles_dans_l_ordre(self):
        libelles = re.findall(r"^\d+\s+(\S.*?)\s+(?:OK|ÉCART|avertissement|—)(?:\s|$)", self.verifier().stdout, flags=re.M)
        self.assertEqual(libelles, [
            "numéros du registre", "réservations", "identifiants de chantier", "versions des lots",
            "chantiers en vol", "tableau", "journal", "livrables et ressources", "checkpoints",
            "taille des checkpoints", "format YAML", "taille des entrées"])

    def test_un_ecart_donne_le_code_1(self):
        self.registre = self.ecrire("registre.md", registre(1, 3))
        sortie = self.verifier()
        self.assertEqual(sortie.code, 1)
        self.assertEqual(sortie.bilan, "VIVANTS · 1 écart(s)")

    def test_un_avertissement_ne_change_pas_le_code(self):
        self.registre = self.ecrire(
            "registre.md", registre(1, 2, 3) + "| **R4** | *réservé par Opus-CdP-Alpha* |\n")
        sortie = self.verifier()
        self.assertEqual(sortie.code, 0)
        self.assertEqual(sortie.bilan, "VIVANTS · aucun écart")

    def test_chemin_du_script_independant_du_dossier_courant(self):
        autre = self.sous_dossier("ailleurs")
        sortie = self.verifier(cwd=autre)
        self.assertEqual(sortie.code, 0, sortie.stdout + sortie.stderr)


class TestAppelsInvalides(CasVerifier):
    def invalide(self, sortie, message: str):
        self.assertEqual(sortie.code, 2, sortie.stdout + sortie.stderr)
        self.assertEqual(sortie.stdout, "")
        self.assertTrue(sortie.stderr.startswith("verifier_vivants : "), sortie.stderr)
        self.assertIn(message, sortie.stderr)

    def test_sans_aucun_argument(self):
        self.invalide(self.lancer(VERIFIER), "argument manquant : --chantiers")

    def test_option_chantiers_manquante(self):
        self.invalide(self.lancer(VERIFIER, "--registre", self.registre), "argument manquant : --chantiers")

    def test_option_registre_manquante(self):
        self.invalide(self.lancer(VERIFIER, "--chantiers", self.chantiers), "argument manquant : --registre")

    def test_fichier_absent(self):
        absent = self.dossier / "absent.md"
        sortie = self.lancer(VERIFIER, "--chantiers", self.chantiers, "--registre", absent)
        self.invalide(sortie, f"fichier introuvable : --registre {absent}")

    def test_chantiers_absent(self):
        absent = self.dossier / "absent.yaml"
        sortie = self.lancer(VERIFIER, "--chantiers", absent, "--registre", self.registre)
        self.invalide(sortie, f"fichier introuvable : --chantiers {absent}")

    def test_dossier_d_archives_absent(self):
        sortie = self.verifier("--archives", self.dossier / "nulle-part")
        self.invalide(sortie, "fichier introuvable : --archives")

    def test_archives_qui_est_un_fichier(self):
        sortie = self.verifier("--archives", self.registre)
        self.invalide(sortie, "fichier introuvable : --archives")

    def test_domaines_absent(self):
        sortie = self.verifier("--domaines", self.dossier / "absent.yaml")
        self.invalide(sortie, "fichier introuvable : --domaines")

    def test_racine_absente(self):
        table = self.ecrire("domaines.yaml", TABLE_DEUX_DOMAINES)
        sortie = self.verifier("--domaines", table, "--racine", self.dossier / "nulle-part")
        self.invalide(sortie, "fichier introuvable : --racine")

    def test_tableau_sans_generateur(self):
        tableau = self.ecrire("chantiers.html", "<html></html>")
        self.invalide(self.verifier("--tableau", tableau), "--tableau et --generateur vont ensemble")

    def test_generateur_sans_tableau(self):
        self.invalide(self.verifier("--generateur", GENERER), "--tableau et --generateur vont ensemble")

    def test_racine_sans_domaines(self):
        self.invalide(self.verifier("--racine", self.dossier), "--racine ne va qu'avec --domaines")

    def test_plafond_sans_domaines(self):
        self.invalide(self.verifier("--plafond-checkpoint", "100"),
                      "--plafond-checkpoint ne va qu'avec --domaines")

    def test_plafond_zero(self):
        table = self.ecrire("domaines.yaml", TABLE_DEUX_DOMAINES)
        sortie = self.verifier("--domaines", table, "--plafond-checkpoint", "0")
        self.invalide(sortie, "--plafond-checkpoint : un entier positif est attendu (0)")

    def test_plafond_pas_un_entier(self):
        table = self.ecrire("domaines.yaml", TABLE_DEUX_DOMAINES)
        for valeur in ("abc", "-5", "1.5", ""):
            with self.subTest(valeur=valeur):
                sortie = self.verifier("--domaines", table, "--plafond-checkpoint", valeur)
                self.invalide(sortie, "un entier positif est attendu")

    def test_les_options_du_controle_12_sans_domaines(self):
        for option in ("--plafond-chantier", "--plafond-registre", "--registre-depuis"):
            with self.subTest(option=option):
                self.invalide(self.verifier(option, "100"), f"{option} ne va qu'avec --domaines")

    def test_les_options_du_controle_12_veulent_un_entier_positif(self):
        table = self.ecrire("domaines.yaml", TABLE_DEUX_DOMAINES)
        for option in ("--plafond-chantier", "--plafond-registre", "--registre-depuis"):
            for valeur in ("abc", "0", "-5", "1.5", "", "٣"):
                with self.subTest(option=option, valeur=valeur):
                    sortie = self.verifier("--domaines", table, option, valeur)
                    self.invalide(sortie, f"{option} : un entier positif est attendu ({valeur})")

    def test_argument_inconnu(self):
        self.invalide(self.verifier("--inconnu", "x"), "argument inconnu : --inconnu")

    def test_valeur_manquante(self):
        sortie = self.lancer(VERIFIER, "--registre", self.registre, "--chantiers")
        self.invalide(sortie, "valeur manquante")

    def test_fichier_illisible_est_un_appel_invalide(self):
        illisible = self.ecrire("registre.md", b"\xff\xfe\x00 pas de l'utf-8", binaire=True)
        sortie = self.lancer(VERIFIER, "--chantiers", self.chantiers, "--registre", illisible)
        self.assertEqual(sortie.code, 2)
        self.assertTrue(sortie.stderr.startswith("verifier_vivants : "))


class TestControle1Numeros(CasVerifier):
    def avec_registre(self, texte: str):
        self.registre = self.ecrire("registre.md", texte)
        return self.verifier()

    def test_ok(self):
        sortie = self.avec_registre(registre(1, 2, 3, 4))
        self.assertEqual(sortie.verdict(1), "OK")
        self.assertEqual(sortie.compte(1), "4 numéros, R1 à R4")
        self.assertEqual(sortie.details(1), [])

    def test_le_plus_petit_numero_n_est_pas_forcement_1(self):
        sortie = self.avec_registre(registre(41, 42, 43))
        self.assertEqual(sortie.verdict(1), "OK")
        self.assertEqual(sortie.compte(1), "3 numéros, R41 à R43")

    def test_ecart_doublon(self):
        sortie = self.avec_registre(registre(1, 2, 2, 3))
        self.assertEqual(sortie.verdict(1), ECART)
        self.assertEqual(sortie.details(1), ["R2 en double (lignes 3, 4)"])
        self.assertEqual(sortie.compte(1), "4 numéros, R1 à R3")
        self.assertEqual(sortie.code, 1)

    def test_ecart_trou_d_un_numero(self):
        sortie = self.avec_registre(registre(1, 3))
        self.assertEqual(sortie.verdict(1), ECART)
        self.assertEqual(sortie.details(1), ["R2 manquant"])

    def test_ecart_trou_de_plusieurs_numeros(self):
        sortie = self.avec_registre(registre(1, 2, 5))
        self.assertEqual(sortie.verdict(1), ECART)
        self.assertEqual(sortie.details(1), ["R3 à R4 (2 numéros) manquants"])
        self.assertEqual(sortie.compte(1), "3 numéros, R1 à R5")

    def test_ecart_plusieurs_trous(self):
        sortie = self.avec_registre(registre(1, 3, 6, 7))
        self.assertEqual(sortie.details(1), ["R2 manquant", "R4 à R5 (2 numéros) manquants"])

    def test_ecart_aucun_numero(self):
        sortie = self.avec_registre("# Registre\nrien ici\n")
        self.assertEqual(sortie.verdict(1), ECART)
        self.assertEqual(sortie.compte(1), "aucun numéro trouvé")
        self.assertEqual(sortie.details(1), ["aucune ligne « | **R<n>** | » dans le registre"])

    def test_les_lignes_qui_ne_sont_pas_des_numeros_sont_ignorées(self):
        sortie = self.avec_registre(registre(1, 2) + "| R3 | pas en gras |\n| **R9 | cassé |\ntexte | **R8** | hors tableau\n")
        self.assertEqual(sortie.verdict(1), "OK")
        self.assertEqual(sortie.compte(1), "2 numéros, R1 à R2")


class TestControle2Reservations(CasVerifier):
    def avec_registre(self, texte: str):
        self.registre = self.ecrire("registre.md", texte)
        return self.verifier()

    def test_ok_aucune_reservation(self):
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(2), "OK")
        self.assertEqual(sortie.compte(2), "aucune réservation en cours")

    def test_avertissement_une_reservation(self):
        sortie = self.avec_registre(registre(1, 2, 3) + "| **R4** | *réservé par Opus-CdP-Alpha* |\n")
        self.assertEqual(sortie.verdict(2), AVERTISSEMENT)
        self.assertEqual(sortie.compte(2), "1 réservation(s) en cours")
        self.assertEqual(sortie.details(2), ["R4 réservé (ligne 5)"])
        self.assertEqual(sortie.verdict(1), "OK", "une réservation est bien un numéro du registre")

    def test_avertissement_plusieurs_reservations(self):
        sortie = self.avec_registre(
            registre(1, 2) + "| **R3** | *réservé par Opus-CdP-Alpha* |\n| **R4** |  *réservé par Opus-CdP-Beta* |\n")
        self.assertEqual(sortie.verdict(2), AVERTISSEMENT)
        self.assertEqual(sortie.compte(2), "2 réservation(s) en cours")
        self.assertEqual(sortie.details(2), ["R3 réservé (ligne 4)", "R4 réservé (ligne 5)"])
        self.assertEqual(sortie.code, 0)

    def test_sans_asterisque_ce_n_est_pas_une_reservation(self):
        sortie = self.avec_registre(registre(1, 2) + "| **R3** | réservé, sans astérisque |\n")
        self.assertEqual(sortie.verdict(2), "OK")


class TestControle3Identifiants(CasVerifier):
    def test_ok(self):
        sortie = self.verifier()
        self.assertEqual((sortie.verdict(3), sortie.compte(3)), ("OK", "2 chantiers"))

    def test_ecart_id_en_double(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir"), bloc("alpha-1", statut="dette"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(3), ECART)
        self.assertEqual(sortie.compte(3), "2 chantiers")
        self.assertEqual(len(sortie.details(3)), 1)
        self.assertRegex(sortie.details(3)[0], r"^id alpha-1 en double \(lignes 3, 6\)$")

    def test_les_entrees_sans_id_ne_sont_pas_des_doublons(self):
        self.chantiers = self.ecrire(
            "chantiers.yaml", "# Chantiers — Essai\n\n- titre: Sans id\n  statut: a-venir\n\n- titre: Autre\n  statut: dette\n")
        self.assertEqual(self.verifier().verdict(3), "OK")

    def test_archives_vides_le_compte_les_mentionne(self):
        sortie = self.verifier("--archives", self.archives())
        self.assertEqual((sortie.verdict(3), sortie.compte(3)), ("OK", "2 chantiers, 0 archivés"))

    def test_archives_ok(self):
        dossier = self.archives(**{"CHANTIERS_2026-03": [bloc("beta-1", statut="recette")]})
        sortie = self.verifier("--archives", dossier)
        self.assertEqual((sortie.verdict(3), sortie.compte(3)), ("OK", "2 chantiers, 1 archivés"))

    def test_ecart_id_vivant_aussi_archive(self):
        dossier = self.archives(**{"CHANTIERS_2026-03": [bloc("alpha-1", statut="recette")]})
        sortie = self.verifier("--archives", dossier)
        self.assertEqual(sortie.verdict(3), ECART)
        self.assertEqual(len(sortie.details(3)), 1)
        self.assertTrue(sortie.details(3)[0].startswith("id alpha-1 aussi archivé (CHANTIERS_2026-03.yaml:"),
                        sortie.details(3))

    def test_ecart_id_archive_deux_fois(self):
        dossier = self.archives(**{"CHANTIERS_2026-02": [bloc("beta-1", statut="recette")],
                                   "CHANTIERS_2026-03": [bloc("beta-1", statut="recette")]})
        sortie = self.verifier("--archives", dossier)
        self.assertEqual(sortie.verdict(3), ECART)
        self.assertEqual(sortie.compte(3), "2 chantiers, 2 archivés")
        self.assertRegex(sortie.details(3)[0], r"^id beta-1 en double dans les archives "
                                              r"\(CHANTIERS_2026-02\.yaml:\d+, CHANTIERS_2026-03\.yaml:\d+\)$")

    def test_sans_archives_un_id_archive_reutilise_passe(self):
        self.archives(**{"CHANTIERS_2026-03": [bloc("alpha-1", statut="recette")]})
        self.assertEqual(self.verifier().verdict(3), "OK")

    def test_seuls_les_fichiers_chantiers_yaml_sont_des_archives(self):
        dossier = self.archives(**{"AUTRE": [bloc("alpha-1", statut="recette")]})
        sortie = self.verifier("--archives", dossier)
        self.assertEqual((sortie.verdict(3), sortie.compte(3)), ("OK", "2 chantiers, 0 archivés"))


class TestControle4Versions(CasVerifier):
    def test_ok(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", version="v1.0.0"),
                            bloc("alpha-2", statut="recette", version="v1.1.0"),
                            bloc("alpha-3", statut="a-venir"))
        sortie = self.verifier()
        self.assertEqual((sortie.verdict(4), sortie.compte(4)), ("OK", "2 versions"))

    def test_ecart_version_portee_deux_fois(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", version="v1.0.0"),
                            bloc("alpha-2", statut="recette", version="v1.0.0"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(4), ECART)
        self.assertEqual(sortie.compte(4), "1 versions")
        self.assertEqual(sortie.details(4), ["version v1.0.0 portée par alpha-1 et alpha-2"])

    # (b) le lot en vol porte une version plus haute que toute autre du même livrable (le numéro d'un correctif)
    def test_en_vol_au_dessus_ok(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="App", version="v1.0009"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="v1.0010"))
        sortie = self.verifier()
        self.assertEqual((sortie.verdict(4), sortie.compte(4)), ("OK", "2 versions"))

    def test_ecart_en_vol_egal_par_ses_nombres(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="App", version="v1.0065"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="v1.65"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(4), ECART)
        self.assertEqual(sortie.details(4), ["alpha-2 : v1.65 n'est pas au-dessus de v1.0065 (alpha-1)"])

    def test_ecart_en_vol_en_dessous_nomme_la_plus_haute(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="App", version="v1.9.0"),
                            bloc("alpha-2", statut="a-cadrer", livrable="App", version="v1.10.0"),
                            bloc("alpha-3", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="v1.2.0"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(4), ECART)
        self.assertEqual(sortie.details(4), ["alpha-3 : v1.2.0 n'est pas au-dessus de v1.10.0 (alpha-2)"])

    # le numéro de dev <PRÉFIXE>-V<x.y.z>+<n> se lit (x, y, z, n), une release (x, y, z, 0) : méthode §2, étape 6
    def test_numero_de_dev_apres_sa_release_et_avant_la_suivante(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="Outil", version="X-V1.2.3"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="Outil", version="X-V1.2.3+4"))
        self.assertEqual(self.verifier().verdict(4), "OK")
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="Outil", version="X-V1.2.4"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="Outil", version="X-V1.2.3+4"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(4), ECART)
        self.assertEqual(sortie.details(4), ["alpha-2 : X-V1.2.3+4 n'est pas au-dessus de X-V1.2.4 (alpha-1)"])

    def test_numero_de_dev_deja_pris_et_autre_prefixe_ignore(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="Outil", version="X-V1.2.3+5"),
                            bloc("alpha-2", statut="recette", livrable="Outil", version="Y-V9.0.0"),
                            bloc("alpha-3", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="Outil", version="X-V1.2.3+4"))
        sortie = self.verifier()
        self.assertEqual(sortie.details(4), ["alpha-3 : X-V1.2.3+4 n'est pas au-dessus de X-V1.2.3+5 (alpha-1)"])

    def test_un_autre_livrable_est_ignore(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="Agent", version="agent-v2.0.0"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="v1.0.0"))
        self.assertEqual(self.verifier().verdict(4), "OK")

    def test_sans_livrable_ignore(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", version="v2.0.0"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", version="v1.0.0"),
                            bloc("alpha-3", statut="recette", livrable="App", version="v3.0.0"),
                            bloc("alpha-4", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="sans-numero"))
        self.assertEqual(self.verifier().verdict(4), "OK")

    def test_ecart_trouve_dans_une_archive(self):
        self.avec_chantiers(bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="v1.1.0"))
        dossier = self.archives(**{"CHANTIERS_2026-03": [bloc("alpha-1", statut="recette", livrable="App",
                                                              version="v1.1.0")]})
        self.assertEqual(self.verifier().verdict(4), "OK", "sans --archives, l'archive n'est pas lue")
        sortie = self.verifier("--archives", dossier)
        self.assertEqual(sortie.verdict(4), ECART)
        self.assertEqual(sortie.compte(4), "1 versions")
        self.assertEqual(sortie.details(4), ["alpha-2 : v1.1.0 n'est pas au-dessus de v1.1.0 (alpha-1)"])

    # (b) seul le jeton de version se compare (la première occurrence de [vV]?n.n[.n…] ou de [vV]n)
    def test_une_valeur_a_hash_et_numero_de_decision_ne_se_compare_pas(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="App",
                                 version="outil au main public 18a2957, sans release (R188)"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="v1.0.0"))
        self.assertEqual(self.verifier().verdict(4), "OK")

    def test_le_jeton_de_version_d_une_valeur(self):
        v = charger(VERIFIER, "verifier_vivants_jeton")
        self.assertEqual(v.nombres("outil au main public 18a2957, sans release (R188)"), ())
        self.assertEqual(v.nombres("v1.10 (R205)"), (1, 10))
        self.assertEqual(v.nombres("AC-V1.5.1"), (1, 5, 1))
        self.assertEqual(v.nombres("agent-v0.1.1"), (0, 1, 1))
        self.assertEqual(v.nombres("v19"), (19,))
        self.assertEqual(v.nombres("sans-numero"), ())

    def test_le_numero_de_decision_d_une_valeur_ne_compte_pas(self):
        # lu (1, 10) et non (1, 10, 205) : au-dessus de v1.9, sous v1.11
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="App", version="v1.9"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="v1.10 (R205)"))
        self.assertEqual(self.verifier().verdict(4), "OK")
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="App", version="v1.10.0"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="v1.10 (R205)"))
        sortie = self.verifier()
        self.assertEqual(sortie.details(4), ["alpha-2 : v1.10 (R205) n'est pas au-dessus de v1.10.0 (alpha-1)"])

    def test_un_jeton_prefixe_en_majuscule(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="App", version="AC-V1.5.1"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="AC-V1.5.0"))
        self.assertEqual(self.verifier().details(4), ["alpha-2 : AC-V1.5.0 n'est pas au-dessus de AC-V1.5.1 (alpha-1)"])

    def test_un_jeton_sans_point(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", livrable="App", version="v19"),
                            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="App", version="v20"))
        self.assertEqual(self.verifier().verdict(4), "OK")


class TestControle5EnVol(CasVerifier):
    def test_ok_avec_cdp(self):
        self.avec_chantiers(bloc("alpha-1", statut="en-vol", cdp="Opus-CdP-Alpha"),
                            bloc("alpha-2", statut="a-venir"))
        sortie = self.verifier()
        self.assertEqual((sortie.verdict(5), sortie.compte(5)), ("OK", "1 en vol"))

    def test_ecart_en_vol_sans_cdp(self):
        self.avec_chantiers(bloc("alpha-1", statut="en-vol"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(5), ECART)
        self.assertEqual(sortie.compte(5), "1 en vol")
        self.assertEqual(sortie.details(5), ["alpha-1 (ligne 3) : cdp absent ou vide"])

    def test_ecart_un_lot_livre_sans_cdp(self):
        self.avec_chantiers(bloc("alpha-1", statut="livre", livrable="app-x", train="t1"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(5), ECART)
        self.assertEqual(sortie.compte(5), "0 en vol")
        self.assertEqual(sortie.details(5), ["alpha-1 (ligne 3) : cdp absent ou vide"])

    def test_ecart_en_vol_avec_cdp_vide(self):
        self.avec_chantiers(bloc("alpha-1", statut="en-vol", cdp=""))
        self.assertEqual(self.verifier().verdict(5), ECART)

    def test_une_entree_sans_id_est_nommee_par_sa_ligne(self):
        self.chantiers = self.ecrire("chantiers.yaml", "# Chantiers — Essai\n\n- titre: Sans id\n  statut: en-vol\n")
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(5), ECART)
        self.assertEqual(sortie.details(5), ["(sans id, ligne 3) (ligne 3) : cdp absent ou vide"])

    def test_les_autres_statuts_n_ont_pas_besoin_de_cdp(self):
        self.avec_chantiers(*(bloc(f"alpha-{n}", statut=s) for n, s in
                              enumerate(("a-venir", "a-cadrer", "dette", "recette"), start=1)))
        sortie = self.verifier()
        self.assertEqual((sortie.verdict(5), sortie.compte(5)), ("OK", "0 en vol"))


class TestControle6Tableau(CasVerifier):
    def setUp(self):
        super().setUp()
        self.tableau = self.dossier / "chantiers.html"
        self.donnees = self.dossier / "chantiers.json"
        self.regenerer()

    def regenerer(self):
        sortie = self.lancer(GENERER, self.chantiers, self.tableau)
        self.assertEqual(sortie.code, 0, sortie.stdout + sortie.stderr)

    def verifier_tableau(self):
        return self.verifier("--tableau", self.tableau, "--generateur", GENERER)

    def test_ok(self):
        sortie = self.verifier_tableau()
        self.assertEqual(sortie.verdict(6), "OK", sortie.stdout)
        self.assertEqual(sortie.compte(6), f"2 chantiers, page {self.tableau.stat().st_size} octets et données "
                                           f"{self.donnees.stat().st_size} octets identiques hors date")
        self.assertEqual(sortie.code, 0)

    def test_ok_malgre_une_autre_date(self):
        texte = self.donnees.read_text(encoding="utf-8")
        self.assertRegex(texte, r"\d{2}/\d{2}/\d{4}")
        self.donnees.write_text(re.sub(r"\d{2}/\d{2}/\d{4}", "01/01/2000", texte), encoding="utf-8")
        self.assertEqual(self.verifier_tableau().verdict(6), "OK")

    def test_ok_avec_une_page_publiee_sous_un_autre_dossier_et_un_autre_nom(self):
        autre = self.sous_dossier("publie")
        tableau = autre / "tableau.html"
        self.assertEqual(self.lancer(GENERER, self.chantiers, tableau).code, 0)
        sortie = self.verifier("--tableau", tableau, "--generateur", GENERER)
        self.assertEqual(sortie.verdict(6), "OK", sortie.stdout)

    def test_ecart_page_desynchronisee_avec_un_autre_projet(self):
        self.chantiers = self.ecrire("chantiers.yaml", yaml(
            bloc("alpha-1", titre="Premier", statut="a-venir", module="module-a"),
            bloc("alpha-2", titre="Deuxième", statut="recette", module="module-a", version="v1.0.0"),
            entete="# Chantiers — Autre projet"))
        sortie = self.verifier_tableau()
        self.assertEqual(sortie.verdict(6), ECART)
        self.assertEqual(sortie.compte(6), "2 chantiers")
        details = sortie.details(6)
        self.assertEqual(len(details), 2, details)
        self.assertTrue(details[0].startswith("la page du tableau diffère de sa régénération (dates masquées) : "
                                              "premier écart à l'octet "), details)
        self.assertTrue(details[1].startswith("le fichier de données diffère de sa régénération (dates masquées) : "
                                              "premier écart à l'octet "), details)
        self.assertEqual(sortie.code, 1)

    def test_ecart_donnees_desynchronisees_page_intacte(self):
        self.avec_chantiers(bloc("alpha-1", titre="Premier", statut="a-venir"),
                            bloc("alpha-2", titre="Deuxième", statut="recette"),
                            bloc("alpha-3", titre="Ajouté après", statut="dette"))
        sortie = self.verifier_tableau()
        self.assertEqual(sortie.verdict(6), ECART)
        self.assertEqual(sortie.compte(6), "3 chantiers")
        self.assertEqual(len(sortie.details(6)), 1, "la page est fixe : elle ne diffère pas, seules les données")
        self.assertTrue(sortie.details(6)[0].startswith("le fichier de données diffère de sa régénération "
                                                        "(dates masquées) : premier écart à l'octet "), sortie.details(6))
        self.assertRegex(sortie.details(6)[0], r"\(ligne \d+\) ; \d+ octets contre \d+ régénérés$")
        self.assertEqual(sortie.code, 1)

    def test_ecart_donnees_modifiees_a_la_main_page_intacte(self):
        self.donnees.write_text(self.donnees.read_text(encoding="utf-8").replace("Premier", "Retouché"), encoding="utf-8")
        sortie = self.verifier_tableau()
        self.assertEqual(sortie.verdict(6), ECART)
        self.assertEqual(len(sortie.details(6)), 1)
        self.assertTrue(sortie.details(6)[0].startswith("le fichier de données diffère"), sortie.details(6))

    def test_ecart_page_modifiee_a_la_main_donnees_intactes(self):
        self.tableau.write_text(self.tableau.read_text(encoding="utf-8") + "<!-- retouche -->\n", encoding="utf-8")
        sortie = self.verifier_tableau()
        self.assertEqual(sortie.verdict(6), ECART)
        self.assertEqual(len(sortie.details(6)), 1)
        self.assertTrue(sortie.details(6)[0].startswith("la page du tableau diffère"), sortie.details(6))

    def test_ecart_fichier_de_donnees_absent(self):
        self.donnees.unlink()
        sortie = self.verifier_tableau()
        self.assertEqual(sortie.verdict(6), ECART)
        self.assertEqual(sortie.details(6), [f"fichier de données absent : {self.donnees}"])
        self.assertEqual(sortie.code, 1)

    def test_ecart_donnees_absentes_et_page_retouchee_donnent_deux_lignes(self):
        self.donnees.unlink()
        self.tableau.write_text(self.tableau.read_text(encoding="utf-8") + "<!-- retouche -->\n", encoding="utf-8")
        details = self.verifier_tableau().details(6)
        self.assertEqual(len(details), 2, details)
        self.assertTrue(details[0].startswith("fichier de données absent : "), details)
        self.assertTrue(details[1].startswith("la page du tableau diffère"), details)

    def test_ecart_generateur_qui_echoue(self):
        faux = self.ecrire("faux_generateur.py", "import sys\nsys.exit(3)\n")
        sortie = self.verifier("--tableau", self.tableau, "--generateur", faux)
        self.assertEqual(sortie.verdict(6), ECART)
        self.assertEqual(sortie.details(6), ["le générateur a échoué (code 3) : sans message"])

    def test_ecart_generateur_qui_refuse_la_source(self):
        self.avec_chantiers(bloc("alpha-1", statut="statut-inconnu"))
        sortie = self.verifier_tableau()
        self.assertEqual(sortie.verdict(6), ECART)
        self.assertTrue(sortie.details(6)[0].startswith("le générateur a échoué (code 1) : ARRÊT : statut inconnu"),
                        sortie.details(6))

    def test_generateur_qui_ne_produit_rien(self):
        vide = self.ecrire("vide.py", "pass\n")
        sortie = self.verifier("--tableau", self.tableau, "--generateur", vide)
        self.assertEqual(sortie.verdict(6), ECART)
        self.assertTrue(sortie.details(6)[0].startswith("le générateur a échoué (code 0)"), sortie.details(6))

    def test_generateur_qui_n_ecrit_que_la_page(self):
        seul = self.ecrire("page_seule.py", "import sys\nopen(sys.argv[2], 'w').write('<html></html>')\n")
        sortie = self.verifier("--tableau", self.tableau, "--generateur", seul)
        self.assertEqual(sortie.verdict(6), ECART)
        self.assertEqual(sortie.details(6), ["le générateur n'a pas écrit le fichier de données chantiers.json"])


class TestControle7Journal(CasVerifier):
    PLAN = "# Plan\n\n| Version | Contenu |\n|---|---|\n| `v1.0.0` | première |\n| `v1.1.0` | seconde |\n"

    def setUp(self):
        super().setUp()
        self.plan = self.ecrire("plan.md", self.PLAN)

    def verifier_journal(self, *options):
        return self.verifier("--journal", self.plan, *options)

    def test_ok_version_en_recette(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", version="v1.1.0"))
        sortie = self.verifier_journal()
        self.assertEqual((sortie.verdict(7), sortie.compte(7)), ("OK", "dernière version v1.1.0"))

    def test_ok_quand_l_id_contient_la_version(self):
        self.avec_chantiers(bloc("lot-v1.1.0", statut="recette"))
        self.assertEqual(self.verifier_journal().verdict(7), "OK")

    def test_seule_la_derniere_version_compte(self):
        self.avec_chantiers(bloc("alpha-1", statut="recette", version="v1.0.0"))
        sortie = self.verifier_journal()
        self.assertEqual(sortie.verdict(7), ECART)
        self.assertEqual(sortie.compte(7), "dernière version v1.1.0")

    def test_ecart_aucune_entree_en_recette(self):
        sortie = self.verifier_journal()
        self.assertEqual(sortie.verdict(7), ECART)
        self.assertEqual(sortie.details(7), ["v1.1.0 : aucune entrée en statut recette ne porte cette version"])

    def test_ecart_l_entree_existe_mais_pas_en_recette(self):
        self.avec_chantiers(bloc("alpha-1", statut="en-vol", cdp="Opus-CdP-Alpha", version="v1.1.0"))
        sortie = self.verifier_journal()
        self.assertEqual(sortie.verdict(7), ECART)
        self.assertEqual(sortie.details(7), [
            "v1.1.0 : aucune entrée en statut recette ne porte cette version",
            "alpha-1 la porte mais est en statut en-vol"])

    def test_ecart_aucune_version_dans_le_journal(self):
        self.plan = self.ecrire("plan.md", "# Plan\n\nrien de versionné\n")
        sortie = self.verifier_journal()
        self.assertEqual(sortie.verdict(7), ECART)
        self.assertEqual(sortie.compte(7), "aucune version")
        self.assertEqual(sortie.details(7), ["aucune ligne « | `v…` | » dans le journal"])

    def test_avec_archives_l_entree_archivee_etait_en_recette(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir"))
        dossier = self.archives(**{"CHANTIERS_2026-03": [bloc("alpha-9", statut="recette", version="v1.1.0")]})
        self.assertEqual(self.verifier_journal().verdict(7), ECART, "sans --archives, l'entrée archivée est invisible")
        self.assertEqual(self.verifier_journal("--archives", dossier).verdict(7), "OK")


class TestControle8Livrables(CasVerifier):
    def controle8(self, *blocs: str):
        self.avec_chantiers(*blocs)
        return self.verifier()

    def test_ok_un_seul_lot_en_vol_par_livrable_et_par_ressource(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="app-x"),
            bloc("alpha-2", statut="a-venir", livrable="app-x"),
            bloc("alpha-3", statut="en-vol", cdp="Opus-CdP-Beta", ressource="machine-1"))
        self.assertEqual(sortie.verdict(8), "OK")
        self.assertEqual(sortie.compte(8), "1 livrables, 1 ressources, 2 en vol, 0 livrés, 0 trains, 0 en attente")

    def test_ecart_deux_lots_en_vol_sur_un_livrable(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="app-x"),
            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Beta", livrable="app-x"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertEqual(sortie.details(8), ["livrable app-x : 2 lots en vol (alpha-1, alpha-2)"])
        self.assertEqual(sortie.compte(8), "1 livrables, 0 ressources, 2 en vol, 0 livrés, 0 trains, 0 en attente")

    def test_ecart_deux_lots_en_vol_sur_une_ressource(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="en-vol", cdp="Opus-CdP-Alpha", ressource="machine-1"),
            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Beta", ressource="machine-1"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertEqual(sortie.details(8), ["ressource machine-1 : 2 lots en vol (alpha-1, alpha-2)"])

    def test_un_livrable_et_une_ressource_de_meme_nom_ne_se_melangent_pas(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="commun"),
            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Beta", ressource="commun"))
        self.assertEqual(sortie.verdict(8), "OK")
        self.assertEqual(sortie.compte(8), "1 livrables, 1 ressources, 2 en vol, 0 livrés, 0 trains, 0 en attente")

    def test_une_entree_qui_porte_les_deux_compte_pour_chacun_et_une_fois_en_vol(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="app-x", ressource="machine-1"),
            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Beta", ressource="machine-1"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertEqual(sortie.details(8), ["ressource machine-1 : 2 lots en vol (alpha-1, alpha-2)"])
        self.assertEqual(sortie.compte(8), "1 livrables, 1 ressources, 2 en vol, 0 livrés, 0 trains, 0 en attente")

    def test_ecart_attend_un_id_qui_n_existe_pas(self):
        sortie = self.controle8(bloc("alpha-1", statut="a-venir", attend="inconnu"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertEqual(sortie.details(8), ["alpha-1 attend inconnu, qui n'existe pas"])
        self.assertEqual(sortie.compte(8), "0 livrables, 0 ressources, 0 en vol, 0 livrés, 0 trains, 1 en attente")

    def test_ecart_un_lot_en_vol_qui_attend(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="a-venir"),
            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", attend="alpha-1"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertEqual(sortie.details(8), ["alpha-2 est en vol mais attend alpha-1"])

    def test_ok_un_lot_suspendu_qui_attend_un_id_existant(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="app-x"),
            bloc("alpha-2", statut="a-venir", livrable="app-x", attend="alpha-1"))
        self.assertEqual(sortie.verdict(8), "OK")
        self.assertEqual(sortie.compte(8), "1 livrables, 0 ressources, 1 en vol, 0 livrés, 0 trains, 1 en attente")

    def test_ok_un_train_un_lot_livre_et_un_en_vol(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="livre", cdp="Opus-CdP-Alpha", livrable="app-x", train="t1"),
            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="app-x", train="t1"))
        self.assertEqual(sortie.verdict(8), "OK")
        self.assertEqual(sortie.compte(8), "1 livrables, 0 ressources, 1 en vol, 1 livrés, 1 trains, 0 en attente")

    def test_ecart_un_lot_livre_sans_train(self):
        sortie = self.controle8(bloc("alpha-1", statut="livre", cdp="Opus-CdP-Alpha", livrable="app-x"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertIn("alpha-1 est livré sans train", sortie.details(8))

    def test_ecart_un_lot_livre_sans_livrable_ni_ressource(self):
        sortie = self.controle8(bloc("alpha-1", statut="livre", cdp="Opus-CdP-Alpha", train="t1"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertEqual(sortie.details(8), ["alpha-1 est livré sans livrable ni ressource"])

    def test_ecart_deux_trains_sur_un_livrable(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="livre", cdp="Opus-CdP-Alpha", livrable="app-x", train="t1"),
            bloc("alpha-2", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="app-x", train="t2"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertEqual(len(sortie.details(8)), 1)
        self.assertTrue(sortie.details(8)[0].startswith("livrable app-x : trains différents"))

    def test_ecart_quatre_lots_dans_un_train(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="livre", cdp="Opus-CdP-Alpha", livrable="app-x", train="t1"),
            bloc("alpha-2", statut="livre", cdp="Opus-CdP-Alpha", livrable="app-x", train="t1"),
            bloc("alpha-3", statut="livre", cdp="Opus-CdP-Alpha", livrable="app-x", train="t1"),
            bloc("alpha-4", statut="en-vol", cdp="Opus-CdP-Alpha", livrable="app-x", train="t1"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertTrue(sortie.details(8)[0].startswith("livrable app-x : 4 lots dans le train, trois au plus"))

    def test_ecart_un_lot_livre_qui_attend(self):
        sortie = self.controle8(
            bloc("alpha-1", statut="a-venir"),
            bloc("alpha-2", statut="livre", cdp="Opus-CdP-Alpha", livrable="app-x", train="t1", attend="alpha-1"))
        self.assertEqual(sortie.verdict(8), ECART)
        self.assertEqual(sortie.details(8), ["alpha-2 est livré mais attend alpha-1"])

    def test_le_controle_8_tourne_sans_autre_option(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", attend="inconnu"))
        sortie = self.lancer(VERIFIER, "--chantiers", self.chantiers, "--registre", self.registre)
        self.assertEqual(sortie.verdict(8), ECART)


TEXTE_CITE_EN_ZERO = "# Checkpoint\n## §0 · État\nOn travaille sur `alpha-1`.\n## La file\n- rien\n"


class CasCheckpoints(CasVerifier):
    """Deux domaines (alpha, beta), leurs checkpoints et quelques chantiers ; chaque test en change une pièce."""

    def setUp(self):
        super().setUp()
        self.table = self.ecrire("domaines.yaml", TABLE_DEUX_DOMAINES)
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint("alpha-1"))
        self.ecrire("CHECKPOINT_BETA.md", checkpoint("beta-1"))
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))

    def verifier_domaines(self, *options, cwd=None):
        return self.verifier("--domaines", self.table, "--racine", self.dossier, *options, cwd=cwd)


class TestControle9Checkpoints(CasCheckpoints):
    def test_ok(self):
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), "OK", sortie.stdout)
        self.assertEqual(sortie.compte(9), "2 domaines, 0 cités clos, 0 non cités, 0 sans section de file")

    def test_racine_par_defaut_le_dossier_courant(self):
        sortie = self.verifier("--domaines", self.table, cwd=self.dossier)
        self.assertEqual(sortie.verdict(9), "OK", sortie.stdout)
        sortie = self.verifier("--domaines", self.table, cwd=self.sous_dossier("ailleurs"))
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertIn("alpha : checkpoint introuvable CHECKPOINT_ALPHA.md", sortie.details(9))

    def test_ecart_la_file_cite_un_chantier_clos_en_recette(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a"),
                            bloc("alpha-0", statut="recette", module="module-a"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint("alpha-1", "alpha-0"))
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["alpha : la file cite alpha-0, clos (recette)"])
        self.assertEqual(sortie.compte(9), "2 domaines, 1 cités clos, 0 non cités, 0 sans section de file")

    def test_ecart_la_file_cite_un_chantier_seulement_archive(self):
        dossier = self.archives(**{"CHANTIERS_2026-03": [bloc("alpha-0", statut="recette")]})
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint("alpha-1", "alpha-0"))
        self.assertEqual(self.verifier_domaines().verdict(9), "OK", "sans --archives, alpha-0 est inconnu")
        sortie = self.verifier_domaines("--archives", dossier)
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["alpha : la file cite alpha-0, clos (archivé)"])

    def test_un_clos_cite_hors_de_la_section_de_file_ne_compte_pas(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a"),
                            bloc("alpha-0", statut="recette", module="module-a"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint("alpha-1", historique=("alpha-0",)))
        self.assertEqual(self.verifier_domaines().verdict(9), "OK")

    def test_la_section_de_file_s_arrete_au_titre_suivant(self):
        texte = "# Checkpoint\n## La file\n- `alpha-1`\n## Autre\n- `alpha-0` clos, mais plus dans la file\n"
        self.ecrire("CHECKPOINT_ALPHA.md", texte)
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a"),
                            bloc("alpha-0", statut="recette", module="module-a"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        self.assertEqual(self.verifier_domaines().verdict(9), "OK")

    def test_le_titre_de_file_est_un_debut_de_ligne(self):
        table = TABLE_DEUX_DOMAINES.replace('file: "## La file"\n  modules: module-a', 'file: "## §3 · La file"\n  modules: module-a')
        self.table = self.ecrire("domaines.yaml", table)
        self.ecrire("CHECKPOINT_ALPHA.md", "# Checkpoint\n## §3 · La file (ce qui vient)\n- `alpha-1`\n")
        self.assertEqual(self.verifier_domaines().verdict(9), "OK")

    def test_ecart_un_ouvert_non_cite(self):
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint())
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["alpha : alpha-1 (a-venir) n'est pas cité au checkpoint"])
        self.assertEqual(sortie.compte(9), "2 domaines, 0 cités clos, 1 non cités, 0 sans section de file")

    def test_chaque_statut_ouvert_doit_etre_cite_mais_pas_recette(self):
        self.avec_chantiers(*(bloc(f"alpha-{n}", statut=s, module="module-a") for n, s in
                              enumerate(("a-venir", "a-cadrer", "dette", "en-vol", "recette"), start=1)),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint())
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.details(9), [
            "alpha : alpha-1 (a-venir) n'est pas cité au checkpoint",
            "alpha : alpha-2 (a-cadrer) n'est pas cité au checkpoint",
            "alpha : alpha-3 (dette) n'est pas cité au checkpoint",
            "alpha : alpha-4 (en-vol) n'est pas cité au checkpoint"])

    def test_ecart_un_ouvert_cite_seulement_hors_de_la_file(self):
        """9c : la citation se cherche dans la section de la file, pas dans tout le checkpoint."""
        self.ecrire("CHECKPOINT_ALPHA.md", TEXTE_CITE_EN_ZERO)
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART, sortie.stdout)
        self.assertEqual(sortie.details(9), ["alpha : alpha-1 (a-venir) n'est pas cité au checkpoint"])
        self.assertEqual(sortie.compte(9), "2 domaines, 0 cités clos, 1 non cités, 0 sans section de file")

    def test_ecart_un_ouvert_cite_seulement_dans_l_historique(self):
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint(historique=("alpha-1",)))
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["alpha : alpha-1 (a-venir) n'est pas cité au checkpoint"])

    def test_un_ouvert_cite_dans_la_file_est_cite_meme_s_il_l_est_aussi_en_zero(self):
        self.ecrire("CHECKPOINT_ALPHA.md", TEXTE_CITE_EN_ZERO.replace("- rien", "- `alpha-1` à faire"))
        self.assertEqual(self.verifier_domaines().verdict(9), "OK")
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint("alpha-1"))
        self.assertEqual(self.verifier_domaines().verdict(9), "OK")

    def test_sans_section_de_file_declaree_la_citation_se_cherche_dans_tout_le_checkpoint(self):
        """Le comportement d'avant ne change pas quand la table ne déclare aucune section de file."""
        self.table = self.ecrire("domaines.yaml", TABLE_DEUX_DOMAINES.replace('file: "## La file"\n  modules: module-a',
                                                                              'file:\n  modules: module-a'))
        self.ecrire("CHECKPOINT_ALPHA.md", TEXTE_CITE_EN_ZERO)
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.details(9), ["alpha : aucune section de file déclarée (file: vide)"])
        self.assertEqual(sortie.compte(9), "2 domaines, 0 cités clos, 0 non cités, 1 sans section de file")

    def test_la_citation_se_fait_entre_accents_graves(self):
        self.ecrire("CHECKPOINT_ALPHA.md", "# Checkpoint\n## La file\n- alpha-1 sans accents graves\n")
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["alpha : alpha-1 (a-venir) n'est pas cité au checkpoint"])

    def test_une_entree_avec_pour_n_est_pas_un_sujet(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a"),
                            bloc("alpha-msg", statut="a-venir", module="module-a", pour="Opus-CdP-Beta"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        self.assertEqual(self.verifier_domaines().verdict(9), "OK")

    def test_ecart_file_vide_dans_la_table(self):
        table = TABLE_DEUX_DOMAINES.replace('file: "## La file"\n  modules: module-a', "file:\n  modules: module-a")
        self.table = self.ecrire("domaines.yaml", table)
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["alpha : aucune section de file déclarée (file: vide)"])
        self.assertEqual(sortie.compte(9), "2 domaines, 0 cités clos, 0 non cités, 1 sans section de file")

    def test_file_vide_la_ligne_precede_les_non_cites_et_9b_ne_s_applique_pas(self):
        table = TABLE_DEUX_DOMAINES.replace('file: "## La file"\n  modules: module-a', "file:\n  modules: module-a")
        self.table = self.ecrire("domaines.yaml", table)
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a"),
                            bloc("alpha-0", statut="recette", module="module-a"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint(historique=("alpha-0",)))
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.details(9), [
            "alpha : aucune section de file déclarée (file: vide)",
            "alpha : alpha-1 (a-venir) n'est pas cité au checkpoint"])

    def test_ecart_checkpoint_introuvable(self):
        (self.dossier / "CHECKPOINT_BETA.md").unlink()
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["beta : checkpoint introuvable CHECKPOINT_BETA.md"])

    def test_ecart_checkpoint_illisible(self):
        self.ecrire("CHECKPOINT_BETA.md", b"\xff\xfe\x00 pas de l'utf-8", binaire=True)
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["beta : checkpoint illisible CHECKPOINT_BETA.md"])

    def test_ecart_section_de_file_introuvable(self):
        self.ecrire("CHECKPOINT_BETA.md", "# Checkpoint\n## Autre chose\n- `beta-1`\n")
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["beta : section de file introuvable « ## La file »"])

    def test_ecart_entree_de_la_table_sans_checkpoint(self):
        table = TABLE_DEUX_DOMAINES + "\n- domaine: gamma\n  cdp: Opus-CdP-Gamma\n"
        self.table = self.ecrire("domaines.yaml", table)
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), ECART)
        self.assertEqual(sortie.details(9), ["entrée de la ligne 15 : domaine ou checkpoint manquant"])
        self.assertEqual(sortie.compte(9), "3 domaines, 0 cités clos, 0 non cités, 0 sans section de file")

    def test_ecart_entree_de_la_table_sans_domaine(self):
        table = TABLE_DEUX_DOMAINES + "\n- cdp: Opus-CdP-Gamma\n  checkpoint: CHECKPOINT_GAMMA.md\n"
        self.table = self.ecrire("domaines.yaml", table)
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.details(9), ["entrée de la ligne 15 : domaine ou checkpoint manquant"])

    def test_un_domaine_en_defaut_n_est_pas_controle_plus_avant(self):
        self.ecrire("CHECKPOINT_BETA.md", "# Checkpoint\n## Autre chose\n")
        self.avec_chantiers(bloc("beta-1", statut="a-cadrer", module="module-b"),
                            bloc("alpha-1", statut="a-venir", module="module-a"))
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint())
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.details(9), [
            "alpha : alpha-1 (a-venir) n'est pas cité au checkpoint",
            "beta : section de file introuvable « ## La file »"])

    def test_affectation_au_domaine_par_cdp(self):
        self.avec_chantiers(bloc("beta-1", statut="a-cadrer", module="module-b"),
                            bloc("zzz-1", statut="a-venir", cdp="Opus-CdP-Alpha"))
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.details(9), ["alpha : zzz-1 (a-venir) n'est pas cité au checkpoint"])

    def test_affectation_au_domaine_par_prefixe(self):
        self.avec_chantiers(bloc("beta-1", statut="a-cadrer", module="module-b"),
                            bloc("alpha-9", statut="a-venir"))
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint())
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.details(9), ["alpha : alpha-9 (a-venir) n'est pas cité au checkpoint"])

    def test_affectation_au_domaine_par_module(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a"),
                            bloc("zzz-1", statut="a-cadrer", module="module-b"))
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.details(9), ["beta : zzz-1 (a-cadrer) n'est pas cité au checkpoint"])

    def test_le_cdp_prime_sur_le_prefixe_et_le_module(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a"),
                            bloc("alpha-2", statut="a-venir", module="module-a", cdp="Opus-CdP-Beta"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        self.ecrire("CHECKPOINT_BETA.md", checkpoint("beta-1"))
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.details(9), ["beta : alpha-2 (a-venir) n'est pas cité au checkpoint"])

    def test_une_entree_sans_domaine_n_est_exigee_nulle_part(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"),
                            bloc("zzz-1", statut="a-venir", module="module-z"))
        self.assertEqual(self.verifier_domaines().verdict(9), "OK")

    def test_modules_et_prefixes_peuvent_etre_vides(self):
        table = ("- domaine: seul\n  cdp: Opus-CdP-Alpha\n  checkpoint: CHECKPOINT_ALPHA.md\n"
                 "  file: ## La file\n  modules:\n")
        self.table = self.ecrire("domaines.yaml", table)
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", cdp="Opus-CdP-Alpha"))
        sortie = self.verifier_domaines()
        self.assertEqual((sortie.verdict(9), sortie.compte(9)),
                         ("OK", "1 domaines, 0 cités clos, 0 non cités, 0 sans section de file"))

    def test_le_checkpoint_se_lit_depuis_la_racine(self):
        sous = self.sous_dossier("vivants")
        (self.dossier / "CHECKPOINT_ALPHA.md").rename(sous / "CHECKPOINT_ALPHA.md")
        (self.dossier / "CHECKPOINT_BETA.md").rename(sous / "CHECKPOINT_BETA.md")
        sortie = self.verifier("--domaines", self.table, "--racine", sous)
        self.assertEqual(sortie.verdict(9), "OK")


class TestControle10Taille(CasCheckpoints):
    def checkpoint_de(self, octets: int, nom: str = "CHECKPOINT_ALPHA.md"):
        base = checkpoint("alpha-1").encode("utf-8")
        self.assertLess(len(base), octets)
        chemin = self.ecrire(nom, base + b"z" * (octets - len(base)), binaire=True)
        self.assertEqual(chemin.stat().st_size, octets)

    def test_ok(self):
        sortie = self.verifier_domaines()
        self.assertEqual((sortie.verdict(10), sortie.compte(10)), ("OK", "2 domaines, 0 au-delà de 10240 octets"))

    def test_ok_pile_au_plafond_par_defaut(self):
        self.checkpoint_de(10240)
        sortie = self.verifier_domaines()
        self.assertEqual((sortie.verdict(10), sortie.compte(10)), ("OK", "2 domaines, 0 au-delà de 10240 octets"))

    def test_ecart_un_octet_au_dessus_du_plafond_par_defaut(self):
        self.checkpoint_de(10241)
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(10), ECART)
        self.assertEqual(sortie.compte(10), "2 domaines, 1 au-delà de 10240 octets")
        self.assertEqual(sortie.details(10), ["alpha : CHECKPOINT_ALPHA.md pèse 10241 octets, plafond 10240"])
        self.assertEqual(sortie.code, 1)

    def test_plafond_donne_par_l_option(self):
        self.checkpoint_de(200)
        sortie = self.verifier_domaines("--plafond-checkpoint", "199")
        self.assertEqual(sortie.verdict(10), ECART)
        self.assertEqual(sortie.compte(10), "2 domaines, 1 au-delà de 199 octets")
        self.assertEqual(sortie.details(10), ["alpha : CHECKPOINT_ALPHA.md pèse 200 octets, plafond 199"])
        sortie = self.verifier_domaines("--plafond-checkpoint", "200")
        self.assertEqual(sortie.verdict(10), "OK")

    def test_plafond_de_un_octet_tous_les_checkpoints(self):
        sortie = self.verifier_domaines("--plafond-checkpoint", "1")
        self.assertEqual(sortie.verdict(10), ECART)
        self.assertEqual(len(sortie.details(10)), 2)
        self.assertEqual(sortie.compte(10), "2 domaines, 2 au-delà de 1 octets")

    def test_le_plafond_se_mesure_en_octets_pas_en_caracteres(self):
        # « é » pèse deux octets : 6 caractères, 7 octets
        self.ecrire("CHECKPOINT_ALPHA.md", "abcdé\n" + "## La file\n- `alpha-1`\n")
        taille = (self.dossier / "CHECKPOINT_ALPHA.md").stat().st_size
        sortie = self.verifier_domaines("--plafond-checkpoint", str(taille - 1))
        self.assertEqual(sortie.verdict(10), ECART)

    def test_un_checkpoint_introuvable_est_ignore(self):
        (self.dossier / "CHECKPOINT_BETA.md").unlink()
        sortie = self.verifier_domaines("--plafond-checkpoint", "1")
        self.assertEqual(sortie.verdict(10), ECART)
        self.assertEqual(sortie.details(10), ["alpha : CHECKPOINT_ALPHA.md pèse "
                                              f"{(self.dossier / 'CHECKPOINT_ALPHA.md').stat().st_size} octets, plafond 1"])
        self.assertEqual(sortie.compte(10), "2 domaines, 1 au-delà de 1 octets")

    def test_une_entree_sans_checkpoint_n_est_pas_comptee(self):
        table = TABLE_DEUX_DOMAINES + "\n- domaine: gamma\n  cdp: Opus-CdP-Gamma\n"
        self.table = self.ecrire("domaines.yaml", table)
        sortie = self.verifier_domaines()
        self.assertEqual((sortie.verdict(10), sortie.compte(10)), ("OK", "2 domaines, 0 au-delà de 10240 octets"))

    def test_le_chemin_est_celui_de_la_table(self):
        table = TABLE_DEUX_DOMAINES.replace("checkpoint: CHECKPOINT_ALPHA.md", "checkpoint: sous/CHECKPOINT_ALPHA.md")
        self.table = self.ecrire("domaines.yaml", table)
        self.ecrire("sous/CHECKPOINT_ALPHA.md", checkpoint("alpha-1") + "z" * 300)
        sortie = self.verifier_domaines("--plafond-checkpoint", "300")
        self.assertEqual(sortie.verdict(10), ECART)
        self.assertTrue(sortie.details(10)[0].startswith("alpha : sous/CHECKPOINT_ALPHA.md pèse "), sortie.details(10))


class TestControle11Format(CasCheckpoints):
    """Le contrôle 11 : chaque valeur est un scalaire YAML sûr (nue et sûre, ou entre guillemets doubles)."""

    def ligne_de(self, chemin, fragment: str) -> int:
        lignes = chemin.read_text(encoding="utf-8").split("\n")
        return next(i for i, ligne in enumerate(lignes, start=1) if fragment in ligne)

    def lignes(self, *chemins) -> int:
        return sum(len(c.read_text(encoding="utf-8").split("\n")) - 1 for c in chemins)

    def test_ok_sur_un_fichier_conforme(self):
        self.avec_chantiers(bloc("alpha-1", titre="Un titre", statut="a-venir", rang="5", recette_le="2026-10-30",
                                 mesure='"texte : suite, avec \\" et \\\\"', cout=""),
                            bloc("alpha-2", statut="recette", refs="R12 · cadrage - rapport"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(11), "OK", sortie.stdout)
        self.assertEqual(sortie.compte(11), f"1 fichiers, {self.lignes(self.chantiers)} lignes lues")
        self.assertEqual(sortie.details(11), [])

    def test_ecart_sur_une_valeur_qui_commence_par_diese(self):
        """Le cas de la table des domaines : « file: ## §1 · La file »."""
        table = TABLE_DEUX_DOMAINES.replace('file: "## La file"\n  modules: module-a', "file: ## §1 · La file\n  modules: module-a")
        self.table = self.ecrire("domaines.yaml", table)
        self.ecrire("CHECKPOINT_ALPHA.md", checkpoint("alpha-1").replace("## La file", "## §1 · La file"))
        sortie = self.verifier_domaines()
        self.assertEqual(sortie.verdict(9), "OK")
        self.assertEqual(sortie.verdict(11), ECART, sortie.stdout)
        self.assertEqual(sortie.details(11)[0], f"{self.table}:{self.ligne_de(self.table, '§1')} : clé file")
        self.assertEqual(sortie.compte(11), "1 valeur(s) non conforme(s), 2 fichiers, "
                                            f"{self.lignes(self.chantiers, self.table)} lignes lues")

    def test_ecart_sur_deux_points_suivis_d_une_espace(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", mesure="texte : suite"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(11), ECART)
        self.assertEqual(sortie.details(11)[0], f"{self.chantiers}:{self.ligne_de(self.chantiers, 'texte : suite')} : clé mesure")

    def test_ecart_sur_une_valeur_qui_finit_par_deux_points(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir"), bloc("alpha-2", statut="a-venir", titre="Attention:"))
        sortie = self.verifier()
        self.assertEqual(sortie.verdict(11), ECART)
        self.assertEqual(sortie.details(11)[0], f"{self.chantiers}:{self.ligne_de(self.chantiers, 'Attention:')} : clé titre")
        self.assertEqual(sortie.code, 1)
        self.assertEqual(sortie.bilan, "VIVANTS · 1 écart(s)")

    def test_le_detail_donne_la_commande_qui_normalise(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", mesure="a : b"))
        sortie = self.verifier()
        self.assertEqual(sortie.details(11)[-1],
                         f"pour normaliser : python3 -B archiver_chantiers.py normaliser --chantiers {self.chantiers}")

    def test_les_cinq_premieres_valeurs_non_conformes_sont_donnees_et_toutes_comptees(self):
        self.avec_chantiers(*(bloc(f"alpha-{n}", statut="a-venir", mesure=f"mesure {n} : suite") for n in range(1, 8)))
        sortie = self.verifier()
        self.assertTrue(sortie.compte(11).startswith("7 valeur(s) non conforme(s), 1 fichiers, "), sortie.compte(11))
        self.assertEqual(len(sortie.details(11)), 5 + 1, "cinq valeurs, puis la commande")
        lignes = [self.ligne_de(self.chantiers, f"mesure {n} :") for n in range(1, 6)]
        self.assertEqual([d.split(" : ")[0] for d in sortie.details(11)[:5]], [f"{self.chantiers}:{n}" for n in lignes])

    def test_les_archives_sont_lues_avec_leur_option_seulement(self):
        dossier = self.archives(**{"CHANTIERS_2026-03": [bloc("old-1", statut="recette", titre="Fini : presque")],
                                   "CHANTIERS_2026-04": [bloc("old-2", statut="recette")]})
        sans = self.verifier()
        self.assertEqual(sans.verdict(11), "OK")
        self.assertTrue(sans.compte(11).startswith("1 fichiers, "), sans.compte(11))
        avec = self.verifier("--archives", dossier)
        self.assertEqual(avec.verdict(11), ECART, avec.stdout)
        self.assertTrue(avec.compte(11).startswith("1 valeur(s) non conforme(s), 3 fichiers, "), avec.compte(11))
        archive = self.dossier / "archives" / "CHANTIERS_2026-03.yaml"
        self.assertEqual(avec.details(11)[0], f"{archive}:{self.ligne_de(archive, 'Fini')} : clé titre")
        self.assertEqual(avec.details(11)[-1], "pour normaliser : python3 -B archiver_chantiers.py normaliser "
                                               f"--chantiers {self.chantiers} --archives {dossier}")

    def test_la_table_est_lue_avec_son_option_seulement(self):
        self.table = self.ecrire("domaines.yaml", TABLE_DEUX_DOMAINES.replace("modules: module-b", "modules: module-b : x"))
        self.assertEqual(self.verifier().verdict(11), "OK")
        avec = self.verifier("--domaines", self.table, "--racine", self.dossier)
        self.assertEqual(avec.verdict(11), ECART, avec.stdout)
        self.assertEqual(avec.details(11)[0], f"{self.table}:{self.ligne_de(self.table, 'module-b : x')} : clé modules")
        self.assertEqual(avec.details(11)[-1], "pour normaliser : python3 -B archiver_chantiers.py normaliser "
                                               f"--chantiers {self.chantiers} --domaines {self.table}")

    def test_le_controle_ne_change_pas_les_autres(self):
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a", mesure="a : b"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        sortie = self.verifier_domaines()
        self.assertEqual([sortie.verdict(r) for r in range(1, 11)],
                         ["OK", "OK", "OK", "OK", "OK", NON_DEMANDE, NON_DEMANDE, "OK", "OK", "OK"])


def octets(texte: str) -> int:
    return len(texte.encode("utf-8"))


def entree_de(id: str, taille: int, **cles) -> str:
    """Une entrée de chantier qui pèse exactement « taille » octets au sens du contrôle 12 : sa clé « mesure » est
    remplie de « x » (ses lignes, chacune suivie d'un saut de ligne)."""
    base = bloc(id, **cles, mesure="")
    vide = sum(octets(ligne) + 1 for ligne in base.split("\n"))
    assert taille >= vide, (taille, vide)
    return bloc(id, **cles, mesure="x" * (taille - vide))


def ligne_du_registre(numero: int, caracteres: int) -> str:
    """Une ligne « | **R<n>** | … | » de exactement « caracteres » caractères (saut de ligne exclu)."""
    debut, fin = f"| **R{numero}** | ", " |"
    return debut + "é" * (caracteres - len(debut) - len(fin)) + fin


class TestControle12Entrees(CasCheckpoints):
    """La table : alpha (module-a, préfixe alpha-), beta (module-b) ; un module inconnu est « hors domaine »."""

    def setUp(self):
        super().setUp()
        self.ecrire_registre()

    def ecrire_registre(self, *lignes: str):
        """Un registre R1 à R3 courts, puis les lignes données (dans l'ordre donné)."""
        self.registre = self.ecrire("registre.md", registre(1, 2, 3) + "".join(ligne + "\n" for ligne in lignes))

    def controle12(self, *options):
        sortie = self.verifier_domaines(*options)
        return sortie.verdict(12), sortie.compte(12), sortie.details(12)

    def test_sans_domaines_non_demande_et_rien_d_autre_ne_change(self):
        sans = self.verifier()
        self.assertEqual(sans.verdict(12), NON_DEMANDE)
        self.assertEqual(re.findall(r"^12 taille des entrées +—  non demandé$", sans.stdout, flags=re.M),
                         ["12 taille des entrées         —  non demandé"])
        self.assertEqual(sans.code, 0)
        self.assertEqual(sans.bilan, "VIVANTS · aucun écart")
        # la ligne du 12 vient après celle du 11 et avant la dernière
        lignes = sans.stdout.rstrip("\n").split("\n")
        self.assertTrue(lignes[-3].startswith("11 "), lignes)
        self.assertTrue(lignes[-2].startswith("12 "), lignes)
        self.assertTrue(lignes[-1].startswith("VIVANTS · "), lignes)

    def test_ok_sans_registre_depuis_le_registre_n_est_pas_mesure(self):
        self.ecrire_registre(ligne_du_registre(4, 5000))
        self.assertEqual(self.controle12(), ("OK", "2 chantiers ouverts, registre non mesuré, 0 au-delà", []))

    def test_ok_avec_registre_depuis(self):
        self.assertEqual(self.controle12("--registre-depuis", "1"), ("OK", "2 chantiers ouverts, 3 entrées du registre, 0 au-delà", []))

    def test_le_plafond_d_un_chantier_est_1536_octets_strictement(self):
        self.avec_chantiers(entree_de("alpha-1", 1536, statut="a-venir", module="module-a"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        self.assertEqual(self.controle12()[0], "OK")
        self.avec_chantiers(entree_de("alpha-1", 1537, statut="a-venir", module="module-a"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        self.assertEqual(self.controle12(), (ECART, "2 chantiers ouverts, registre non mesuré, 1 au-delà",
                                             ["alpha : chantier alpha-1 pèse 1537 octets, plafond 1536"]))

    def test_le_code_de_retour_compte_le_controle_12(self):
        self.avec_chantiers(entree_de("alpha-1", 1600, statut="a-venir", module="module-a"),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        sortie = self.verifier_domaines()
        self.assertEqual((sortie.code, sortie.bilan), (1, "VIVANTS · 1 écart(s)"))

    def test_la_taille_se_mesure_en_octets_utf_8(self):
        # chaque « é » pèse deux octets : 1000 caractères en font 2000
        self.avec_chantiers(bloc("alpha-1", statut="a-venir", module="module-a", mesure="é" * 1000),
                            bloc("beta-1", statut="a-cadrer", module="module-b"))
        taille = sum(octets(ligne) + 1 for ligne in
                     bloc("alpha-1", statut="a-venir", module="module-a", mesure="é" * 1000).split("\n"))
        self.assertGreater(taille, 2000)
        self.assertEqual(self.controle12()[2], [f"alpha : chantier alpha-1 pèse {taille} octets, plafond 1536"])

    def test_les_lignes_vides_et_les_lignes_diese_ne_comptent_pas(self):
        # l'entrée de 1536 octets, plus des lignes vides, un commentaire en retrait et un bandeau de section qui suit
        entree = entree_de("alpha-1", 1536, statut="a-venir", module="module-a")
        lignes = entree.split("\n")
        entree = "\n".join([lignes[0], "", "  # une note qui ne compte pas", *lignes[1:], "   "])
        texte = ("# Chantiers\n\n" + entree + "\n\n# ═══════ une section ═══════\n# " + "x" * 3000 + "\n\n"
                 + bloc("beta-1", statut="a-cadrer", module="module-b") + "\n")
        self.chantiers = self.ecrire("chantiers.yaml", texte)
        self.assertEqual(self.controle12()[0], "OK", self.verifier_domaines().stdout)

    def test_la_derniere_entree_va_jusqu_a_la_fin_du_fichier(self):
        self.avec_chantiers(bloc("beta-1", statut="a-cadrer", module="module-b"),
                            entree_de("alpha-1", 1700, statut="a-venir", module="module-a"))
        self.assertEqual(self.controle12()[2], ["alpha : chantier alpha-1 pèse 1700 octets, plafond 1536"])

    def test_les_statuts_ouverts_sont_mesures_et_la_recette_non(self):
        for statut in ("a-venir", "a-cadrer", "dette", "en-vol"):
            with self.subTest(statut=statut):
                self.avec_chantiers(entree_de("alpha-1", 1600, statut=statut, module="module-a", cdp="Opus-CdP-Alpha"))
                self.assertEqual(self.controle12(), (ECART, "1 chantiers ouverts, registre non mesuré, 1 au-delà",
                                                     ["alpha : chantier alpha-1 pèse 1600 octets, plafond 1536"]))
        for statut in ("recette", "autre", ""):
            with self.subTest(statut=statut):
                self.avec_chantiers(entree_de("alpha-1", 1600, statut=statut or None, module="module-a"))
                self.assertEqual(self.controle12(), ("OK", "0 chantiers ouverts, registre non mesuré, 0 au-delà", []))

    def test_un_chantier_ouvert_puis_en_recette_la_ligne_disparait(self):
        self.avec_chantiers(entree_de("alpha-1", 1700, statut="a-venir", module="module-a"))
        self.assertEqual(len(self.controle12()[2]), 1)
        self.avec_chantiers(entree_de("alpha-1", 1700, statut="recette", module="module-a"))
        self.assertEqual(self.controle12()[2], [])

    def test_un_id_arbitre_n_est_ni_mesure_ni_compte(self):
        self.avec_chantiers(entree_de("arbitre-c9-checkpoint-alpha-20260101", 2000, statut="a-cadrer", module="methode",
                                      pour="Opus-CdP-Alpha"),
                            bloc("alpha-1", statut="a-venir", module="module-a"))
        self.assertEqual(self.controle12(), ("OK", "1 chantiers ouverts, registre non mesuré, 0 au-delà", []))

    def test_un_id_qui_contient_arbitre_sans_commencer_par_lui_est_mesure(self):
        self.avec_chantiers(entree_de("alpha-arbitre-1", 2000, statut="a-venir", module="module-a"))
        self.assertEqual(len(self.controle12()[2]), 1)

    def test_une_entree_avec_pour_est_mesuree(self):
        self.avec_chantiers(entree_de("alpha-1", 1600, statut="a-cadrer", module="module-a", pour="Opus-CdP-Alpha"))
        self.assertEqual(self.controle12()[1], "1 chantiers ouverts, registre non mesuré, 1 au-delà")

    def test_les_archives_ne_sont_pas_mesurees(self):
        dossier = self.archives(**{"CHANTIERS_2026-01": [entree_de("vieux-1", 5000, statut="recette", module="module-a")]})
        sortie = self.verifier_domaines("--archives", dossier)
        self.assertEqual((sortie.verdict(12), sortie.compte(12)), ("OK", "2 chantiers ouverts, registre non mesuré, 0 au-delà"))

    def test_le_domaine_se_lit_comme_au_controle_9_et_le_reste_est_hors_domaine(self):
        self.avec_chantiers(
            entree_de("x-par-cdp", 1600, statut="a-venir", module="module-b", cdp="Opus-CdP-Alpha"),
            entree_de("alpha-par-prefixe", 1601, statut="a-venir", module="module-b"),
            entree_de("y-par-module", 1602, statut="dette", module="module-b"),
            entree_de("z-orphelin", 1603, statut="a-cadrer", module="inconnu"),
            entree_de("w-sans-module", 1604, statut="a-cadrer"))
        self.assertEqual(self.controle12()[2], [
            "alpha : chantier x-par-cdp pèse 1600 octets, plafond 1536",
            "alpha : chantier alpha-par-prefixe pèse 1601 octets, plafond 1536",
            "beta : chantier y-par-module pèse 1602 octets, plafond 1536",
            "hors domaine : chantier z-orphelin pèse 1603 octets, plafond 1536",
            "hors domaine : chantier w-sans-module pèse 1604 octets, plafond 1536"])

    def test_une_entree_sans_id_est_nommee_par_sa_ligne_et_hors_domaine(self):
        base = bloc("beta-1", statut="a-cadrer", module="module-b")
        sans_id = "- statut: a-venir\n  mesure: " + "x" * 1600
        self.avec_chantiers(base, sans_id)
        ligne = (self.dossier / "chantiers.yaml").read_text(encoding="utf-8").split("\n").index("- statut: a-venir") + 1
        self.assertEqual(self.controle12()[2], [
            f"hors domaine : chantier (sans id, ligne {ligne}) pèse {octets(sans_id) + 1} octets, plafond 1536"])

    def test_les_lignes_de_chantiers_suivent_l_ordre_du_fichier_puis_viennent_celles_du_registre(self):
        self.avec_chantiers(entree_de("beta-1", 1700, statut="a-venir", module="module-b"),
                            entree_de("alpha-1", 1800, statut="a-venir", module="module-a"))
        self.ecrire_registre(ligne_du_registre(4, 900), ligne_du_registre(5, 801))
        verdict, compte, lignes = self.controle12("--registre-depuis", "4")
        self.assertEqual((verdict, compte), (ECART, "2 chantiers ouverts, 2 entrées du registre, 4 au-delà"))
        self.assertEqual(lignes, ["beta : chantier beta-1 pèse 1700 octets, plafond 1536",
                                  "alpha : chantier alpha-1 pèse 1800 octets, plafond 1536",
                                  "registre : R4 compte 900 caractères, plafond 800",
                                  "registre : R5 compte 801 caractères, plafond 800"])

    def test_le_plafond_du_chantier_est_celui_de_l_option(self):
        self.avec_chantiers(entree_de("alpha-1", 2000, statut="a-venir", module="module-a"),
                            entree_de("beta-1", 1500, statut="a-venir", module="module-b"))
        self.assertEqual(self.controle12("--plafond-chantier", "1499")[2], [
            "alpha : chantier alpha-1 pèse 2000 octets, plafond 1499", "beta : chantier beta-1 pèse 1500 octets, plafond 1499"])
        self.assertEqual(self.controle12("--plafond-chantier", "1500")[2],
                         ["alpha : chantier alpha-1 pèse 2000 octets, plafond 1500"])
        self.assertEqual(self.controle12("--plafond-chantier", "2000")[0], "OK")

    def test_le_plafond_du_registre_est_800_caracteres_strictement_et_sans_le_saut_de_ligne(self):
        self.ecrire_registre(ligne_du_registre(4, 800))
        self.assertEqual(self.controle12("--registre-depuis", "4"), ("OK", "2 chantiers ouverts, 1 entrées du registre, 0 au-delà", []))
        self.ecrire_registre(ligne_du_registre(4, 801))
        self.assertEqual(self.controle12("--registre-depuis", "4"), (
            ECART, "2 chantiers ouverts, 1 entrées du registre, 1 au-delà",
            ["registre : R4 compte 801 caractères, plafond 800"]))

    def test_le_registre_se_mesure_en_caracteres_pas_en_octets(self):
        ligne = ligne_du_registre(4, 700)
        self.assertGreater(octets(ligne), 800)
        self.ecrire_registre(ligne)
        self.assertEqual(self.controle12("--registre-depuis", "4")[0], "OK")

    def test_le_plafond_du_registre_est_celui_de_l_option(self):
        self.ecrire_registre(ligne_du_registre(4, 500), ligne_du_registre(5, 1001))
        self.assertEqual(self.controle12("--registre-depuis", "4", "--plafond-registre", "499")[2], [
            "registre : R4 compte 500 caractères, plafond 499", "registre : R5 compte 1001 caractères, plafond 499"])
        self.assertEqual(self.controle12("--registre-depuis", "4", "--plafond-registre", "1000")[2],
                         ["registre : R5 compte 1001 caractères, plafond 1000"])

    def test_seules_les_entrees_depuis_le_numero_donne_sont_mesurees(self):
        self.ecrire_registre(ligne_du_registre(4, 900), ligne_du_registre(5, 900), ligne_du_registre(6, 900))
        self.assertEqual(self.controle12("--registre-depuis", "5"), (
            ECART, "2 chantiers ouverts, 2 entrées du registre, 2 au-delà",
            ["registre : R5 compte 900 caractères, plafond 800", "registre : R6 compte 900 caractères, plafond 800"]))
        self.assertEqual(self.controle12("--registre-depuis", "7"),
                         ("OK", "2 chantiers ouverts, 0 entrées du registre, 0 au-delà", []))

    def test_une_reservation_n_est_pas_mesuree_ni_comptee(self):
        self.ecrire_registre("| **R4** | *réservé par Opus-CdP-Alpha, " + "x" * 2000 + "* |")
        sortie = self.verifier_domaines("--registre-depuis", "4")
        self.assertEqual((sortie.verdict(12), sortie.compte(12)), ("OK", "2 chantiers ouverts, 0 entrées du registre, 0 au-delà"))
        self.assertEqual(sortie.verdict(2), AVERTISSEMENT)

    def test_les_lignes_qui_ne_sont_pas_des_entrees_du_registre_ne_comptent_pas(self):
        self.ecrire_registre("Une phrase " + "x" * 2000, "| décision sans numéro | " + "x" * 2000 + " |")
        self.assertEqual(self.controle12("--registre-depuis", "1")[1], "2 chantiers ouverts, 3 entrées du registre, 0 au-delà")

    def test_une_entree_du_registre_n_a_pas_de_domaine_meme_si_elle_nomme_un_cdp(self):
        ligne = "| **R4** | " + "Opus-CdP-Alpha " * 100 + " |"
        self.ecrire_registre(ligne)
        self.assertEqual(self.controle12("--registre-depuis", "4")[2], [
            f"registre : R4 compte {len(ligne)} caractères, plafond 800"])

    def test_les_controles_1_a_11_ne_changent_pas(self):
        avec = self.verifier_domaines("--registre-depuis", "1", "--plafond-chantier", "10")
        sans = self.verifier_domaines()
        self.assertEqual([(avec.verdict(r), avec.compte(r), avec.details(r)) for r in range(1, 12)],
                         [(sans.verdict(r), sans.compte(r), sans.details(r)) for r in range(1, 12)])

    def test_la_docstring_decrit_le_controle_12_et_ses_options(self):
        doc = charger(VERIFIER, "verifier_vivants_doc").__doc__
        for attendu in ("Les douze contrôles", "12. taille des entrées", "--plafond-chantier", "--plafond-registre",
                        "--registre-depuis", "1536 par défaut", "800 par défaut"):
            self.assertIn(attendu, doc)


class TestFonctions(CasTemporaire):
    """Des appels directs aux fonctions du script, quand c'est plus net que la ligne de commande."""

    @classmethod
    def setUpClass(cls):
        cls.v = charger(VERIFIER, "verifier_vivants_sous_test")

    def test_plages(self):
        self.assertEqual(self.v.plages([20, 25, 26, 27]), ["R20", "R25 à R27 (3 numéros)"])
        self.assertEqual(self.v.plages([]), [])
        self.assertEqual(self.v.plages([1, 2]), ["R1 à R2 (2 numéros)"])

    def test_lire_chantiers_garde_la_ligne_et_ignore_commentaires_et_lignes_vides(self):
        chemin = self.ecrire("chantiers.yaml", "# commentaire\n\n- id: a\n  statut: dette\n# autre\n  titre: Un titre: avec deux-points\n")
        entrees = self.v.lire_chantiers(chemin)
        self.assertEqual(len(entrees), 1)
        self.assertEqual(entrees[0]["id"], "a")
        self.assertEqual(entrees[0]["_ligne"], 3)
        self.assertEqual(entrees[0]["_fichier"], "chantiers.yaml")
        self.assertEqual(entrees[0]["titre"], "Un titre: avec deux-points")

    def test_lire_chantiers_rend_une_valeur_entre_guillemets_sans_guillemets_ni_echappements(self):
        chemin = self.ecrire("chantiers.yaml", '- id: a\n  titre: "Un \\"titre\\" avec \\\\ et : deux-points"\n  vide: ""\n')
        entree = self.v.lire_chantiers(chemin)[0]
        self.assertEqual(entree["titre"], 'Un "titre" avec \\ et : deux-points')
        self.assertEqual(entree["vide"], "")

    def test_lire_chantiers_lit_une_valeur_nue_non_conforme_comme_avant(self):
        chemin = self.ecrire("chantiers.yaml", '- id: a\n  titre: texte : suite\n  ouvert: "sans fin\n  mi: "a" b\n'
                                                '  fin: "a\\"\n  autre: "a\\n"\n  diese: ## titre\n')
        entree = self.v.lire_chantiers(chemin)[0]
        self.assertEqual((entree["titre"], entree["ouvert"], entree["mi"]), ("texte : suite", '"sans fin', '"a" b'))
        self.assertEqual((entree["fin"], entree["autre"], entree["diese"]), ('"a\\"', '"a\\n"', "## titre"))

    def test_lire_chantiers_lit_la_table_des_domaines_entre_guillemets(self):
        chemin = self.ecrire("domaines.yaml", '- domaine: alpha\n  file: "## §1 · La file"\n')
        self.assertEqual(self.v.lire_chantiers(chemin)[0]["file"], "## §1 · La file")

    def test_valeur_conforme(self):
        conformes = ["", "texte", "a:b", "a#b", "5", "2026-10-30", "R12 · cadrage", "x - y", "texte avec `code`", "à é · —", 'x"y"', "it's",
                     '"x : y"', '"## titre"', '"a \\" b \\\\ c"', '""', "http://exemple.fr/a"]
        for valeur in conformes:
            self.assertTrue(self.v.valeur_conforme(valeur), f"conforme : {valeur!r}")
        non_conformes = ["a: b", "a :", "fin:", "x # y", "## titre", "- item", "? q", ": x", ",x", "[x]", "]x", "{x}", "}x",
                         "&x", "*x", "!x", "|x", ">x", "'x'", '"x', '"a" b', '"a\\n"', "%x", "@x", "`x`",
                         "a\tb", "a\x01b", "a\x85b", "a\u2028b"]
        for valeur in non_conformes:
            self.assertFalse(self.v.valeur_conforme(valeur), f"non conforme : {valeur!r}")

    def test_lire_chantiers_ignore_ce_qui_precede_la_premiere_entree(self):
        chemin = self.ecrire("chantiers.yaml", "orphelin: valeur\n- id: a\n")
        self.assertEqual([e["id"] for e in self.v.lire_chantiers(chemin)], ["a"])

    @SANS_PYYAML
    def test_un_fichier_conforme_se_lit_comme_par_pyyaml(self):
        texte = yaml(bloc("alpha-1", titre='"Un \\"titre\\" : suite"', rang="5", recette_le="2026-10-30", mesure="", refs="R1 · R2"),
                     bloc("alpha-2", titre="Attention:oui", file='"## §1 · La file"'))
        chemin = self.ecrire("chantiers.yaml", texte)
        self.assertEqual(sans_position(self.v.lire_chantiers(chemin)), lecture_pyyaml(texte))

    def test_section_de_file(self):
        texte = "# T\n## La file\nun\ndeux\n## Suite\ntrois\n"
        self.assertEqual(self.v.section_de_file(texte, "## La file"), "## La file\nun\ndeux")
        self.assertEqual(self.v.section_de_file(texte, "## Suite"), "## Suite\ntrois\n")
        self.assertIsNone(self.v.section_de_file(texte, "## Absente"))

    def test_domaine_de_premier_qui_convient_regle_apres_regle(self):
        domaines = [{"domaine": "un", "cdp": "X", "modules": "m1", "prefixes": "p-"},
                    {"domaine": "deux", "cdp": "Y", "modules": "m2"}]
        domaine_de = self.v.domaine_de
        self.assertEqual(domaine_de({"id": "p-1", "cdp": "Y", "module": "m1"}, domaines), "deux")
        self.assertEqual(domaine_de({"id": "p-1", "module": "m2"}, domaines), "un")
        self.assertEqual(domaine_de({"id": "q-1", "module": "m2"}, domaines), "deux")
        self.assertIsNone(domaine_de({"id": "q-1", "module": "m3"}, domaines))
        self.assertIsNone(domaine_de({"id": "q-1"}, domaines))

    def test_controle_numeros_sur_un_registre_vide(self):
        chemin = self.ecrire("registre.md", "")
        verdict, compte, _ = self.v.controle_numeros(chemin)
        self.assertEqual((verdict, compte), (ECART, "aucun numéro trouvé"))


if __name__ == "__main__":
    unittest.main()
