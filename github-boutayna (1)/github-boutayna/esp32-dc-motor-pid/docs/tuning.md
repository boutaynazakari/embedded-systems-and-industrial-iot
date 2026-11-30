# Méthode de réglage du PID

1. Charger le firmware, ouvrir `supervisor.py`, `SP 500` puis `RUN`.
2. **Kp seul** (Ki = Kd = 0) : augmenter jusqu'à une réponse rapide avec léger dépassement ; noter l'erreur statique restante.
3. **Ajouter Ki** pour annuler l'erreur statique ; augmenter jusqu'à ce que l'erreur disparaisse en un temps acceptable sans oscillation.
4. **Kd** (souvent inutile sur une vitesse de moteur CC, car le signal est bruité) : n'ajouter que si le dépassement reste gênant.
5. Tester une perturbation de charge (freiner l'axe) et vérifier le temps de récupération.
6. Reporter les gains retenus et les courbes mesurées dans ce dossier, à côté des courbes de simulation.

Les gains par défaut (Kp = 0,25 ; Ki = 2,0) viennent du modèle de `simulation/motor_sim.py` avec des paramètres moteur typiques : c'est un point de départ, pas un résultat de banc.
