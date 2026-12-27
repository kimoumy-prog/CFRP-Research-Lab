# Guide du laboratoire CFRP

Double-cliquez sur **Launch-CFRP-Lab.cmd** à la racine. Gardez la console ouverte. Au premier démarrage, la création de l’index peut prendre quelques instants. Si le navigateur ne s’ouvre pas, consultez http://127.0.0.1:8741 après le démarrage du serveur. Pour arrêter le serveur, utilisez Ctrl+C dans la console.

L’interface est en anglais. Sur mobile, ouvrez le menu en haut à gauche. Les tableaux se parcourent aussi horizontalement.

1. **Overview** — Choisissez une barre pour ouvrir la lecture de cette acquisition. Les indicateurs et liens de source donnent accès aux résultats locaux.
2. **Composite explorer** — Sélectionnez un thème, une couche, la séparation et l’opacité. Faites glisser le modèle pour le tourner, utilisez la molette pour zoomer. Les mécanismes sont pédagogiques.
3. **Experimental rig** — Identifiez le tube, les mors, le capteur et l’acquisition. Les conditions sont celles de la publication. Leur attribution à chaque fichier est inconnue.
4. **Acoustic data** — Choisissez l’intervalle, la grandeur, le minimum, le statut et le tri. Cliquez sur SetID pour lire les valeurs originales. Filtered CSV exporte toutes les lignes filtrées de cet intervalle.
5. **Signatures** — Basculez entre PCA et UMAP. Cliquez sur une bande pour isoler le groupe, puis sur un point pour retrouver le fichier et l’événement. Les cartes montrent un échantillon. Les totaux portent sur tous les événements.
6. **Anomaly review** — Comparez les votes, les scores et les statuts. Le tri énergétique de cette vue est limité à la file de revue. Pour tous les événements, utilisez Acoustic data. Un statut n’établit aucune panne.
7. **Temporal replay** — Sélectionnez la vitesse, la grandeur et une fenêtre. Play et Pause contrôlent la lecture. Le curseur indique une fenêtre entière. Les lignes ambre sont des transitions candidates et non des ruptures confirmées.
8. **Validation** — Comparez les modèles au niveau des événements ou des fenêtres. Une bonne séparation géométrique ne prouve aucun mécanisme physique.
9. **Research library** — Consultez les rapports, leurs sources et les figures téléchargeables.

**Présentation.** Presentation lance sept chapitres de 14 secondes. Utilisez les flèches gauche et droite, Espace pour la pause et Échap pour quitter. Le bouton d’agrandissement active le plein écran. Fermez une fiche événement avant de reprendre.

**Graphismes.** Performance réduit la résolution et l’anticrénelage. Balanced est le réglage par défaut avec WebGL 2. Cinematic augmente la finesse. Le mode 2D propose des schémas simplifiés. Le réglage système de réduction des mouvements désactive l’introduction automatique. Skip intro permet aussi de la passer.

Les données proviennent d’essais de laboratoire. Aucun résultat ne constitue une consigne de maintenance, une décision de sécurité aérienne ou une estimation de durée de vie.
