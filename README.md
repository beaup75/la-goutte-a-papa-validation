# La Goutte à Papa | Validation fonctionnelle

Ce dépôt déploie sur GitHub Pages l'application complète provenant de `beaup75/la-goutte-a-papa`, branche `validation`, avec le thème `theme-ivoire.css`.

## Important
- **Même projet Supabase que la production** : les modifications de recettes et de membres affectent les vraies données familiales.
- L'URL et la clé publique Supabase se configurent dans l'interface du site de validation, sans les inscrire dans GitHub.
- Dans Supabase > Authentication > URL Configuration > Redirect URLs, ajouter exactement `https://<scrubbed-url-domain>/la-goutte-a-papa-validation/%60.
- Les sessions et réglages stockés dans le navigateur sont propres à l'origine de prévisualisation. Configurer Supabase une fois sur ce site.
- Après chaque modification de la branche `validation` du dépôt principal, lancer manuellement le workflow `Publier la validation fonctionnelle` dans Actions de ce dépôt pour rafraîchir la prévisualisation.
- La branche `main` du dépôt de production reste inchangée.

Adresse de prévisualisation : https://<scrubbed-url-domain>/la-goutte-a-papa-validation/
