# Fonctionnement

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `Inserts.py` | boîte de dialogue, aperçu, création des trous |
| `inserts_data.py` | tableaux de trous, modèles, dernier choix – sans import de Fusion, testable hors ligne |
| `inserts_core.py` | mécanique commune du modèle de base : langues, gestionnaires, bouton de la barre d'outils |

## Du clic au trou

1. Chaque élément sélectionné est lu avec l'endroit où il a été cliqué.
2. Les points d'esquisse et les centres de cercle placent le trou avec `setPositionBySketchPoint`. Une face utilise l'endroit cliqué,
   les points de construction et les coins utilisent la face choisie, les deux avec `setPositionByPoint`.
3. Avec un lamage, le trou est un trou lamé, sinon un trou simple ; la profondeur est une étendue par distance.
4. Chaque endroit devient une fonction de trou à part dans le composant actif.

## Vérifications

Le bouton OK reste grisé tant que le trou est impossible (diamètre ou profondeur 0, lamage plus étroit que le trou ou
plus profond que lui), qu'aucun point n'est sélectionné, ou qu'un point de construction ou un coin n'a pas de face.
