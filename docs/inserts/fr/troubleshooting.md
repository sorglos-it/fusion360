# Dépannage

| Message ou symptôme | Cause | Que faire |
| --- | --- | --- |
| OK reste grisé | aucun point, trou impossible ou un coin sans face | vérifiez la sélection et les valeurs personnalisées |
| Un point de construction ou un coin nécessite une face plane | le point seul ne dit pas dans quelle face percer | sélectionnez une **Face** |
| Saisissez un nom pour le modèle | *Enregistrer comme modèle* avec un nom vide | saisissez d'abord un nom |
| Les trous sortent de la pièce | la normale de l'esquisse pointe dans l'autre sens | cochez **Inverser la direction** |
| Aucun trou dans un corps d'un autre composant | les trous vont dans le composant actif | activez d'abord ce composant |
| Aucun panneau de barre d'outils approprié trouvé | les panneaux SOLID ont changé dans cette version de Fusion | signalez-le avec la version de Fusion |

## Limites connues

- Pas encore testé dans Fusion lui-même : création du trou, lamage, inversion et le cas proxy (corps dans des occurrences).
- Le fond du trou est plat (angle de pointe 180°).
