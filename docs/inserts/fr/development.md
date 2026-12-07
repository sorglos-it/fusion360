# Développement

## Dossiers

| Chemin | Contenu |
| --- | --- |
| `apps/desktop-inserts/Inserts` | le module tel qu'il est copié dans Fusion |
| `apps/desktop-inserts/tests/test_inserts.py` | test hors ligne |
| `tools/inserts/` | relais de test et script de l'icône |
| `docs/inserts/` | cette documentation |

## Test hors ligne

```powershell
python tools/inserts/test_inserts.py
```

Il exécute la vérification du modèle de base (manifeste, import, cinq fichiers de langue, icônes), puis contrôle les tableaux, le fichier de modèles
et les règles de sélection des points.

## Icône

```powershell
python tools/inserts/make_icon.py
```

## Modifier un tableau

Modifiez `RUTHEX` ou `JLC3DP` dans `inserts_data.py`, gardez à jour le commentaire de source au-dessus du tableau et lancez le test.
N'entrez aucune valeur que le fabricant ne publie pas.
