# Utilisation

## Placer des trous

1. Appuyez sur **Inserts filetés** dans l'onglet SOLID.
2. Choisissez le **Fabricant** : Ruthex, JLC3DP ou Personnalisé.
3. Choisissez la **Taille**. Le cadre *Trou* affiche le diamètre, la profondeur, le lamage et la paroi minimale d'après le tableau.
4. Cliquez sur les endroits dans **Points**. Plusieurs à la fois sont possibles. Sont acceptés :
   - les points d'esquisse et les cercles d'esquisse (le centre est utilisé),
   - un endroit sur une face plane (le trou est placé exactement là où vous avez cliqué).
5. **Inverser la direction** retourne les trous s'ils sortent du mauvais côté ; il n'y a pas d'aperçu.
6. Appuyez sur **OK**. Chaque endroit devient une fonction de trou à part dans la chronologie.

Les points sélectionnés avant d'appuyer sur le bouton sont repris.

## Tailles personnalisées et modèles

1. Choisissez le fabricant **Personnalisé**. Les champs de diamètre, de profondeur et de lamage apparaissent.
2. Un diamètre de lamage de 0 signifie aucun lamage.
3. Saisissez un **Nom du modèle** et appuyez sur **Enregistrer comme modèle**. Le modèle apparaît maintenant sous *Taille*.
4. Choisir un modèle remplit les champs ; pour le mettre à jour, modifiez les valeurs et enregistrez sous le même nom.

## Écrous et vis

Sous *Fabricant / norme*, il y a aussi cinq pièces normalisées. Chaque point reçoit une poche et un trou de passage
à travers toute la pièce (ISO 273, moyen).

| Choix | Ce qui est coupé |
| --- | --- |
| Trou de passage | trou simple, diamètre = passage (ISO 273 moyen) + jeu (0 par défaut), traversant ou jusqu'à une profondeur |
| Écrou hexagonal ISO 4032 | poche hexagonale, profondeur = hauteur de l'écrou + jeu |
| Écrou autofreiné DIN 985 | logement hexagonal, profondeur = hauteur totale avec bague nylon + jeu |
| Écrou carré DIN 562 | poche carrée, profondeur = hauteur de l'écrou + jeu |
| Vis à tête fraisée ISO 10642 | fraisure à 90°, diamètre = tête + 2 × jeu |
| Vis à tête cylindrique ISO 4762 | lamage pour la tête, tête + jeu |
| Vis à tête bombée ISO 7380 | lamage pour la tête, tête + jeu |

- Avec **Traversant** désactivé, le champ *Profondeur du trou* apparaît pour un trou borgne de cette profondeur.
- Le **Jeu** (par défaut 0.2 mm) est ajouté de chaque côté de la poche pour que les pièces imprimées s'ajustent. Il ne vient pas d'une norme.
- La **Rotation** tourne la poche de l'écrou ; à 0° un côté est le long de l'axe x de l'esquisse.

## Ce qui est mémorisé

Le fabricant, la taille, les valeurs personnalisées et *Inverser la direction* du dernier OK sont conservés, même après un redémarrage de Fusion.
