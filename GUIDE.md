# Guide : démarrer un nouveau projet avec ce modèle

Ce dépôt est un **modèle** (template). Il sert de point de départ à chaque nouveau projet d'IA ou de data science, pour que tous tes projets aient la même structure propre.

## 1. Créer le projet

1. Sur la page de ce dépôt, clique sur **Use this template** › **Create a new repository**.
2. Donne un nom clair, en anglais, en minuscules avec des tirets : `rul-prediction-cmapss`, `house-price-regression`.
   Évite `first_project`, `test`, `projet_final`.
3. Ajoute une description d'une phrase.

## 2. Le récupérer sur ton ordinateur

```bash
git clone https://github.com/ChissKanza/<nom-du-projet>.git
cd <nom-du-projet>
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
pytest                          # doit afficher : 2 passed
```

## 3. Travailler

| Quoi | Où |
|---|---|
| Explorer, tester des idées | `notebooks/01_exploration.ipynb`, `02_...` |
| Code réutilisable (nettoyage, modèles, métriques) | `src/` |
| Vérifier que ce code marche | `tests/` |
| Décrire les données (source, licence) | `data/README.md` |

Règle d'or : **un notebook explore, `src/` garde ce qui marche.** Dès qu'une fonction est copiée dans deux notebooks, elle va dans `src/` avec un test.

## 4. Enregistrer son travail (Git)

```bash
git add .
git commit -m "Add baseline model"     # message court, en anglais, au présent
git push
```

Fais un commit à chaque étape qui fonctionne, pas un seul à la fin.

## 5. Avant de montrer le projet

- [ ] Le README est rempli : problème, données, méthode, résultats, limites.
- [ ] Les résultats sont comparés à une base simple (baseline).
- [ ] Aucun mot de passe, clé d'API ou donnée personnelle dans le dépôt.
- [ ] `pytest` passe (le badge vert de GitHub Actions le confirme).
- [ ] Un collègue peut installer et lancer le projet en suivant seulement le README.

## Ce qui est déjà configuré

- `.gitignore` : ignore les caches Python, les environnements virtuels, `.env` et les données brutes.
- `.github/workflows/tests.yml` : lance `pytest` et le contrôle de style `ruff` à chaque envoi sur GitHub.
- `LICENSE` : MIT. Change le nom si le projet est commun (ajoute les co-auteurs).
