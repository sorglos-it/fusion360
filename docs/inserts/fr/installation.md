# Installation

## Prérequis

Autodesk Fusion 360 sous Windows ou macOS. Rien d'autre.

## Copier le module complémentaire

Copiez le dossier `apps/desktop-inserts/Inserts` dans le dossier des modules complémentaires de Fusion :

| Système | Chemin |
| --- | --- |
| Windows | `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns\` |
| macOS | `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns/` |

## Premier démarrage

1. Dans Fusion : **Utilitaires → ADD-INS → Add-Ins**.
2. Sélectionnez *Inserts*, cochez *Exécuter au démarrage*, appuyez sur **Exécuter**.
3. Le bouton se trouve dans l'onglet **SOLID**, sous *Créer*. Son nom indique la version, par exemple *Inserts filetés (1.0.0.1)*.

## Désinstallation

Arrêtez le module dans la même boîte de dialogue et supprimez le dossier. Les modèles restent dans le dossier de données décrit dans [settings.md](settings.md) ; supprimez-le aussi si vous voulez les effacer.
