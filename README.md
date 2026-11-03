# Test de nao : l'impact du contexte métier

Test de [nao](https://github.com/getnao/nao), agent analytique open source, sur une petite base de 6 pompes (DuckDB).

## Mise en place
1. `creer_base.py` crée la base `pompes.duckdb` (6 pompes de test).
2. `nao init` puis `nao sync` : nao génère son contexte (colonnes, aperçu) dans `pompes-nao/databases/`.
3. `nao chat` : questions en langage naturel, modèle DeepSeek (fournisseur compatible OpenAI).

## Expérience : « Quelles pompes ont un corps en inox ? »

| | Résultat |
|---|---|
| **Sans règle métier** | 2 pompes sur 4 : l'agent cherche seulement le mot « inox » et oublie CF8M et Duplex |
| **Avec `RULES.md`** (définition des nuances d'inox) | 4 pompes sur 4 |

![Avant](captures/1_avant.png)
![Règle ajoutée](captures/2_rules.png)
![Après](captures/3_apres.png)

## Conclusion
Quelques lignes de contexte métier, sans changer ni le code ni la base, suffisent à corriger une réponse fausse mais présentée avec assurance.