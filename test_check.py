"""Vérifie que check.py bloque bien la génération quand un lieu disparaît.

Usage : python3 test_check.py
"""
import json, os, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def lancer_check(modifier=None):
    """Copie check.py, data.json et lieux.txt dans un dossier temporaire, applique la modification, lance check.py."""
    with tempfile.TemporaryDirectory() as d:
        for f in ("check.py", "data.json", "lieux.txt"):
            shutil.copy(os.path.join(HERE, f), d)
        if modifier:
            chemin = os.path.join(d, "data.json")
            zones = json.load(open(chemin, encoding="utf-8"))
            modifier(zones)
            json.dump(zones, open(chemin, "w", encoding="utf-8"), ensure_ascii=False)
        return subprocess.run([sys.executable, "-I", os.path.join(d, "check.py")], capture_output=True, text=True)


class TestCheck(unittest.TestCase):
    def test_donnees_actuelles_ok(self):
        self.assertEqual(lancer_check().returncode, 0)

    def test_lieu_supprime_bloque(self):
        def supprimer(zones):
            zones[0]["places"].pop(0)
        r = lancer_check(supprimer)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("Lieu disparu", r.stdout)

    def test_type_inconnu_bloque(self):
        def mauvais_type(zones):
            zones[0]["places"][0]["c"] = "Discothèque"
        r = lancer_check(mauvais_type)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("type inconnu", r.stdout)


if __name__ == "__main__":
    unittest.main()
