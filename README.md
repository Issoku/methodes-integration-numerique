# 📊 Étude de la convergence des méthodes d'intégration numérique

> **Auteur : Issam DJABBAR**  
> Projet personnel d'analyse numérique autour de l'approximation d'intégrales, de l'algorithmique et de la comparaison de différentes méthodes numériques.

---

# 💡 Origine du projet

Ce projet est né à la suite d'un devoir surveillé de physique dans lequel une question demandait d'implémenter en Python une méthode permettant de calculer numériquement une intégrale.

N'ayant pas réussi à résoudre correctement cette partie, j'ai voulu comprendre ce qui se cachait derrière cette question : comment une opération mathématique continue comme une intégrale pouvait-elle être transformée en une suite d'instructions exécutables par un ordinateur ?

Plutôt que de simplement apprendre une solution, j'ai choisi d'explorer progressivement les méthodes d'intégration numérique en commençant par la méthode des rectangles, qui constitue une première approche intuitive du problème.

L'objectif de ce projet est donc de faire le lien entre :

- **Mathématiques appliquées** : approximation d'une intégrale et étude de l'erreur ;
- **Informatique** : traduction d'un raisonnement mathématique en algorithme ;
- **Physique numérique** : utilisation de méthodes numériques pour résoudre un problème concret.

---

# 🎯 Problématique

> Comment un ordinateur peut-il approximer une intégrale, et comment la précision du résultat évolue-t-elle lorsque l'on améliore la méthode utilisée ?

---

# 🧠 Démarche suivie

Je n'ai pas commencé par chercher directement la méthode la plus performante. J'ai choisi de suivre une progression logique :

1. Comprendre une méthode simple : les rectangles ;
2. Observer ses limites ;
3. Chercher des approximations plus précises ;
4. Comparer expérimentalement les différentes méthodes.

L'idée principale était de ne pas seulement obtenir une valeur numérique, mais de comprendre **pourquoi** certaines méthodes fonctionnent mieux que d'autres.

La démarche adoptée pour chaque méthode a été :

- implémentation de l'algorithme ;
- test sur une fonction connue ;
- comparaison avec la valeur exacte ;
- calcul de l'erreur ;
- analyse des résultats.

---

# 🛠️ Développement du projet

## 1. Première étape : méthode des rectangles

La première méthode étudiée est celle des rectangles.

Le principe est de découper l'intervalle d'intégration en plusieurs parties et d'approcher l'aire sous la courbe par une somme d'aires de rectangles.

J'ai commencé par implémenter :

- rectangles à gauche ;
- rectangles à droite ;
- rectangles au point milieu.

Cette étape m'a permis de comprendre l'importance du choix du point d'évaluation de la fonction.

---

## 2. Débogage et compréhension des erreurs

Lors de la première implémentation, j'ai rencontré une erreur liée à la gestion des indices Python.

Mon programme utilisait initialement :

```python
range(0, n-1)
```

pensant parcourir les `n` subdivisions.

Cependant, Python exclut la borne supérieure dans `range()`. Le programme ne réalisait donc pas le nombre attendu de calculs.

La correction :

```python
range(n)
```

m'a permis de retrouver des résultats cohérents.

Cette erreur m'a montré l'importance de vérifier les résultats numériques obtenus plutôt que de considérer directement un programme comme correct.

---

## 3. Visualisation du principe d'approximation

Pour mieux comprendre les différences entre les méthodes, j'ai ajouté une partie visualisation avec Matplotlib.

Cette étape m'a notamment permis d'observer pourquoi la méthode du point milieu est souvent plus précise que les rectangles classiques.

Lorsque la hauteur du rectangle est prise au centre de chaque intervalle, les zones où l'approximation surestime la courbe et celles où elle la sous-estime ont tendance à mieux se compenser.

---

## 4. Extension vers des méthodes plus précises

Après avoir étudié les différentes variantes de la méthode des rectangles, j'ai voulu comprendre comment améliorer l'approximation obtenue.

La méthode des rectangles est intéressante car elle permet de comprendre intuitivement le principe de l'intégration numérique, mais elle possède une limite importante : elle considère que la fonction est constante sur chaque sous-intervalle.

Or, une courbe réelle possède généralement une variation à l'intérieur de chaque intervalle. L'idée suivante a donc été d'utiliser des approximations qui prennent davantage en compte la forme de la courbe.

J'ai ainsi ajouté deux méthodes supplémentaires :

- **la méthode des trapèzes** ;
- **la méthode de Simpson**.

L'objectif n'était pas seulement d'obtenir une meilleure précision, mais de comprendre le lien entre le type d'approximation choisi et l'amélioration du résultat numérique.

---

### 🔹 Méthode des trapèzes : remplacer une courbe par des segments

La méthode des rectangles considère une portion de courbe comme une constante.

La méthode des trapèzes apporte une première amélioration : au lieu d'utiliser uniquement une hauteur, elle relie deux points successifs de la fonction par un segment de droite.

L'aire sous la courbe est alors approchée par une succession de trapèzes.

| Méthode | Approximation locale |
|---|---|
| Rectangles | Fonction constante |
| Trapèzes | Segment de droite |

Cette méthode permet de mieux suivre l'évolution de la fonction entre deux points, ce qui réduit généralement l'erreur obtenue.

---

### 🔹 Méthode de Simpson : prendre en compte la courbure

La méthode de Simpson va encore plus loin.

Au lieu d'approximer la fonction par une constante ou un segment de droite, elle utilise une approximation polynomiale de degré 2, c'est-à-dire une parabole.

L'idée est que sur un petit intervalle, une parabole peut représenter plus fidèlement une courbe qu'une droite.

| Méthode | Approximation locale |
|---|---|
| Rectangles | Fonction constante |
| Trapèzes | Segment de droite |
| Simpson | Parabole |

Cette méthode est particulièrement efficace pour les fonctions régulières, car elle prend en compte la courbure de la fonction.

---

### 🔹 Une contrainte mathématique : le nombre de subdivisions

Lors de l'implémentation de Simpson, une contrainte supplémentaire apparaît.

La méthode fonctionne en regroupant les intervalles deux par deux afin de construire les approximations paraboliques. Le nombre de subdivisions doit donc obligatoirement être pair.

J'ai ajouté une vérification directement dans le programme afin d'éviter une utilisation incorrecte de la méthode :

```python
if n % 2 != 0:
    raise ValueError("n doit être pair pour la méthode de Simpson")

```

---

# 📐 Modélisation mathématique

L'intervalle d'étude est divisé en `n` parties de largeur :

$$
h=\frac{b-a}{n}
$$

## Rectangles à gauche

$$
I \approx h\sum_{i=0}^{n-1}f(a+ih)
$$

## Rectangles à droite

$$
I \approx h\sum_{i=1}^{n}f(a+ih)
$$

## Rectangles au point milieu

$$
I \approx h\sum_{i=0}^{n-1}
f\left(a+ih+\frac{h}{2}\right)
$$

## Méthode des trapèzes

$$
I \approx h
\left(
\frac{f(a)+f(b)}{2}
+
\sum_{i=1}^{n-1}f(a+ih)
\right)
$$

## Méthode de Simpson

$$
I \approx
\frac{h}{3}
\left[
f(a)+f(b)
+
4\sum_{i\ impair}f(a+ih)
+
2\sum_{i\ pair}f(a+ih)
\right]
$$

---

# 📈 Expérimentation numérique

Pour comparer les méthodes, j'ai utilisé :

$$
f(x)=x^2
$$

sur l'intervalle :

$$
[0,2]
$$

La valeur exacte est :

$$
\int_0^2x^2dx=\frac{8}{3}
$$

soit :

$$
2.6666666667
$$

L'erreur absolue utilisée pour comparer les résultats est :

$$
|I_{exact}-I_{approx}|
$$

---

# 🔍 Observations

Les résultats obtenus confirment les différences théoriques entre les méthodes.

- Les rectangles gauche et droite convergent lentement ;
- Le point milieu et les trapèzes donnent une meilleure précision ;
- Simpson est particulièrement performant sur les fonctions régulières.

Les ordres de convergence théoriques sont :

| Méthode | Ordre de convergence |
|---|---|
| Rectangles gauche/droite | $\mathcal{O}(h)$ |
| Point milieu | $\mathcal{O}(h^2)$ |
| Trapèzes | $\mathcal{O}(h^2)$ |
| Simpson | $\mathcal{O}(h^4)$ |

Dans le cas particulier de :

$$
f(x)=x^2
$$

la méthode de Simpson donne exactement le résultat attendu car la fonction est un polynôme de degré inférieur ou égal à 3.

---

## Visualisation de la méthode des rectangles

La méthode consiste à approximer l'aire sous la courbe par une somme d'aires de rectangles.

![Approximation par rectangles](images/resultat.png)

L'écart entre la courbe réelle et les rectangles représente l'erreur d'approximation.


Cette visualisation montre l'approximation de :

$$
\int_0^2 x^2 dx
$$

par la méthode des rectangles à gauche avec 10 subdivisions.
---

# 🚀 Compétences développées

## Mathématiques

- Calcul intégral
- Analyse numérique
- Approximation et estimation d'erreurs
- Étude de convergence

## Informatique

- Programmation Python
- Algorithmique
- Débogage
- Visualisation scientifique avec Matplotlib

## Méthodologie

- Transformer un problème concret en modèle mathématique
- Vérifier expérimentalement des résultats théoriques
- Améliorer progressivement une solution

---

# 🔮 Améliorations envisagées

- Ajouter une analyse graphique de l'évolution de l'erreur ;
- Tester les méthodes sur différentes fonctions (`sin(x)`, `exp(x)`, ...) ;
- Vérifier expérimentalement les ordres de convergence ;
- Comparer avec des bibliothèques scientifiques comme SciPy ;
- Étudier des méthodes plus avancées comme l'intégration adaptative.

---

# 🎯 Conclusion personnelle

Ce projet m'a permis de découvrir comment un concept mathématique abstrait peut être transformé en un algorithme concret.

Au-delà du calcul d'une intégrale, cette étude m'a surtout appris l'importance de la démarche expérimentale : formuler une idée, programmer une solution, analyser les résultats et chercher à comprendre les écarts observés.

C'est cette approche à l'intersection des mathématiques, de l'informatique et de la modélisation qui motive mon intérêt pour une poursuite d'études en Mathématiques-Informatique.