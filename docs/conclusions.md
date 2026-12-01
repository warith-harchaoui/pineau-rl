---
title: "Apprentissage par renforcement : A-t-on écouté Joelle Pineau en 2018 ?"
subtitle: "Un état de l'art revisité. Chaque faille qu'elle a montrée en 2018, mesurée dans les articles de 2018 à 2026 et dans nos propres expériences"
author: "Warith Harchaoui"
date: "24 novembre 2026"
lang: fr
bibliography: refs.bib
link-citations: true
---

# Résumé {.unnumbered}

En 2018, la chercheuse Joelle Pineau a donné deux conférences devant les plus grands congrès de
l'intelligence artificielle. Elle y a montré, chiffres à l'appui, pourquoi on avait du mal à croire
les résultats d'un domaine alors en pleine gloire : l'apprentissage par renforcement profond, qui
apprend à une machine à agir par essais et erreurs. Nous y avons relevé seize failles. Le code des
articles manquait. Les réglages restaient secrets. Les méthodes concurrentes étaient moins bien
réglées que la méthode défendue. Les expériences reposaient sur trop peu d'essais, dont on gardait
les meilleurs. Aucun test statistique ne venait trancher. On évaluait même les agents sur les
situations qui avaient servi à les entraîner [@pineau2018iclr; @pineau2018neurips;
@henderson2018matters].

Ce document reprend la liste entière, faille par faille. Il pose chaque fois la même question :
huit ans plus tard, l'avons-nous écoutée ? Deux instruments répondent. Le premier est un sondage :
nous relisons des articles avec la grille de lecture de Pineau, complétée par une seconde grille
pour les failles qu'elle laissait sans mesure. Nous avons lu 50 articles de 2018 et un premier
tirage de 50 articles de 2025 et 2026. Ce premier tirage compte 14 articles de RL classique
(robotique, jeux, contrôle), trop peu pour détecter un changement : nous l'avons complété jusqu'à
50. Le second instrument rassemble des expériences : nous refaisons celles de 2018 avec les
algorithmes de 2026, en écrivant le protocole avant le premier entraînement.

Première surprise : notre lecture de 2018 s'écarte des chiffres de Pineau. Elle trouve 55 %
d'articles qui donnent tous les réglages de leur méthode, quand Pineau en comptait 90 %. Nous
jugeons donc chaque faille à grille égale, en comparant le RL classique de 2026 à notre propre
lecture de 2018, avec les mêmes grilles et les mêmes lecteurs. Quatre pratiques ont changé. Le lien
vers le code passe de 31 % à 74 % des articles, la sensibilité à un réglage montrée de 44 % à 80 %,
le calcul chiffré de 27 % à 58 %, une incertitude rapportée de 63 % à 88 %. Le code et le calcul résistent à toutes les coupes que nous avons tentées, la sensibilité à presque toutes. La quatrième, l'incertitude, est fragile : elle ne passe plus la correction de Holm quand on retire les treize articles lus en partie par un autre modèle (p = 0,07). Lues sur 20 articles par année entre les deux
dates, elles montent lentement, sans saut juste après la liste de contrôle que NeurIPS impose depuis
2019. D'autres pratiques n'ont pas bougé de façon détectable : un
test statistique (6 % puis 12 %), des références décrites avec tous leurs réglages (35 % puis 29 %),
une évaluation tenue à part (33 % puis 45 %), la version des bancs d'essai (23 % puis 26 %). Nos
expériences précisent la faille la plus
célèbre. Sur nos trente essais, deux groupes de cinq tirés au hasard ne trompent un test
statistique que dans 1,2 % des cas. Le test se laisse tromper quand on trie les essais (31 %). Garder
les meilleurs gonfle le score de 33 %. Elles montrent aussi pourquoi un résultat trop beau se vérifie : notre
propre référence s'est effondrée, une erreur de notre code semblait l'expliquer. Sa correction n'a rien changé. Le script officiel du recueil plafonne de même : la recette publiée a vieilli avec les bibliothèques. Le chiffre le plus frappant de 2018, un t de 9 entre deux groupes du même programme, trouve son explication : le script publié par Peter Henderson mesure la dispersion des épisodes et ignore celle des graines aléatoires. Appliqué à nos essais de TRPO, il dépasse 9 dans 38 % des tirages au hasard. Sur nos quatre algorithmes, le meilleur change avec la tâche, mais PPO y dispose de cinq fois plus de pas que SAC et CrossQ : à budget égal et avec vingt graines aléatoires, CrossQ mène sur les quatre tâches. Une physique modifiée de 20 % bouleverse le classement sur Hopper : le premier y finit dernier.

# Deux conférences en 2018

**Vancouver, puis Montréal.** Au printemps 2018, Joelle Pineau, professeure à l'université McGill
de Montréal et directrice du laboratoire montréalais de recherche en intelligence artificielle de
Facebook, monte sur la scène d'ICLR (*International Conference on Learning Representations*,
conférence internationale sur l'apprentissage des représentations), à Vancouver. En décembre, elle
reprend et augmente son propos à NeurIPS (*Neural Information Processing Systems*), à Montréal.
ICLR, NeurIPS et ICML (*International Conference on Machine Learning*) forment le trio de tête des
congrès où se publie la recherche en apprentissage automatique. Sa conférence d'ICLR s'intitule
« Reproductibilité, réutilisabilité et robustesse en apprentissage par renforcement profond ».
Celle de NeurIPS, donnée comme conférence Posner, s'intitule « Apprentissage par renforcement
reproductible, réutilisable et robuste ».

**Une question simple.** Si une équipe publie un résultat, une autre équipe qui suit la recette
obtient-elle le même ? Pineau part d'un sondage de la revue *Nature* : sur 1 576 chercheurs de
toutes disciplines, plus de 70 % disaient avoir déjà échoué à reproduire l'expérience d'un collègue
[@baker2016reproducibility]. Dans le même sondage, 52 % des chercheurs voient une crise
« significative » de la reproductibilité, 38 % une crise « légère ». Pineau a posé la même question
à vingt spécialistes de l'apprentissage automatique lors d'un atelier, en décembre 2017 : 80 % y
voient une crise, légère ou significative [@pineau2018iclr]. Elle cite ensuite une phrase de deux chercheurs de Stanford,
Buckheit et Donoho, écrite en 1995 pour condenser une idée de leur collègue Jon Claerbout : un
article scientifique sur le calcul est seulement la publicité de la recherche. La recherche
elle-même, c'est l'environnement logiciel complet et l'ensemble des instructions qui ont produit
les figures [@buckheit1995wavelab]. Puis elle montre, figure après figure, ce qui manque à son propre
domaine pour mériter la confiance. Les figures viennent pour la plupart d'un article de son
équipe, signé Peter Henderson et ses coauteurs [@henderson2018matters].

**Ce que nous faisons de cette conférence.** Huit ans ont passé. Le domaine a changé de taille et
de terrain. NeurIPS a adopté en 2019 la liste de contrôle que Pineau proposait
[@pineau2021improving]. D'autres congrès ont suivi avec leurs propres listes. Nous voulons savoir ce qu'elle a changé dans les articles eux-mêmes. Nous
prenons donc sa liste de failles comme une grille, nous l'appliquons aux articles d'aujourd'hui,
puis à nos propres expériences. C'était la règle qu'elle demandait : la critique s'applique
d'abord à soi.

# Ce qu'il faut savoir pour suivre

Ce document s'adresse à qui n'a jamais entraîné d'agent. Six notions suffisent.

**L'apprentissage par renforcement.** Un programme, l'agent, agit dans un monde, l'environnement.
À chaque pas, il observe une situation, choisit une action, reçoit une récompense chiffrée. Il
cherche la façon d'agir, appelée politique, qui rapporte le plus de récompense au total. Notre
exemple fil rouge s'appelle HalfCheetah : un guépard articulé, dessiné en deux dimensions dans un
simulateur de physique. L'agent commande ses six articulations. Il reçoit une récompense quand le
guépard avance. Au début il gigote, au bout d'un million de pas il court. On parle
d'apprentissage par renforcement profond (*deep reinforcement learning*, abrégé RL dans la suite)
quand la politique est un réseau de neurones.

**La graine aléatoire.** L'entraînement tire beaucoup de nombres au hasard : les poids de départ
du réseau, les actions d'exploration, la position initiale du guépard. Un ordinateur fabrique ce
hasard à partir d'un nombre de départ, la graine aléatoire (*random seed*). Même programme, même
graine aléatoire : même résultat. Même programme, autre graine aléatoire : autre résultat. Un
« essai » désigne dans ce document un entraînement complet avec une graine aléatoire donnée.

**L'hyperparamètre.** Le réseau apprend ses poids tout seul. D'autres réglages restent à la main
de l'expérimentateur : la vitesse d'apprentissage, la taille du réseau, le nombre d'exemples traités
à la fois. Ce sont les hyperparamètres. Le résultat en dépend beaucoup.

**La référence.** Pour montrer qu'une méthode nouvelle fait mieux, un article la compare à des
méthodes existantes, appelées références (*baselines*). La comparaison est loyale quand toutes ont
reçu le même soin de réglage.

**Le banc d'essai.** Un banc d'essai (*benchmark*) est un ensemble de tâches standard sur lesquelles
tout le monde se compare. Pour le RL de 2018, les guépards, sauteurs et marcheurs du simulateur
MuJoCo (*Multi-Joint dynamics with Contact*) [@todorov2012mujoco] servaient de banc d'essai. Pour les modèles de langue de 2026, ce sont
des recueils de problèmes de mathématiques corrigés.

**Le test statistique et l'intervalle de confiance.** Deux moyennes diffèrent toujours un peu. Un
test statistique chiffre la probabilité d'observer un écart au moins aussi grand si les deux
méthodes étaient en vérité équivalentes : c'est la valeur p. Par convention, p < 0,05 fait déclarer
l'écart « significatif ». Un intervalle de confiance à 95 % donne une plage de valeurs compatibles
avec les données : plus il est large, moins la mesure est sûre. Nous employons l'intervalle de
Wilson, adapté aux proportions calculées sur peu d'articles [@wilson1927probable].

# Du backgammon aux modèles de langue

**Vingt ans avec un seul exemple.** En 1995, Gerald Tesauro, chercheur chez IBM, décrit TD-Gammon :
un réseau de neurones qui apprend le backgammon en jouant contre lui-même. Sa version 2.1 atteint
un niveau de maître « extrêmement proche » de celui des meilleurs joueurs humains
[@tesauro1995tdgammon]. À Vancouver, Pineau raconte que les chercheurs du RL ont cité ce résultat
pendant près de vingt ans comme le plus remarquable de leur domaine. AlphaGo, vainqueur de Lee
Sedol au go en 2016, leur a enfin donné un autre exemple [@silver2016alphago; @pineau2018iclr].

**Un domaine qui a grandi très vite.** Pineau commence à travailler sur le RL vers 1999. Vers
2000, à un atelier sur le RL du congrès NIPS (le nom de NeurIPS jusqu'en 2018), trente-cinq
personnes occupent la salle. En 2016, elle compte environ treize mille articles de RL publiés dans
l'année. Avec un tel volume, note-t-elle, un nouveau venu peine à savoir lesquels font vraiment
avancer le domaine [@pineau2018iclr].

**Des erreurs qui commencent à coûter.** À la fin de sa conférence de Vancouver, Pineau dit
pourquoi ces questions lui importent tant. Longtemps, le RL a joué au backgammon et à rien
d'autre, si bien que ses imprécisions ne coûtaient rien. Il s'approche maintenant, dit-elle, de
problèmes qui comptent : la conception de traitements médicaux, la gestion des ressources
naturelles, des réseaux d'énergie et des systèmes financiers [@pineau2018iclr]. Le doute venait
aussi des praticiens. En février 2018, Alex Irpan, de l'équipe de recherche Google Brain, écrit
sur son blog : « Quand quelqu'un me demande si l'apprentissage par renforcement peut résoudre son
problème, je lui réponds que non. Je pense avoir raison au moins 70 % du temps. » Pineau projette
l'adresse de ce billet à NeurIPS [@irpan2018rlhard; @pineau2018neurips].

**Le RL apprend à converser.** En 2022, OpenAI décrit InstructGPT, un modèle de langue affiné en
deux temps. Des annotateurs écrivent d'abord des exemples de bonnes réponses, que le modèle apprend
à imiter. Ils classent ensuite plusieurs réponses du modèle, de la meilleure à la pire. Un
apprentissage par renforcement à partir de ces retours humains (RLHF, *reinforcement learning from
human feedback*) fait le reste. Les évaluateurs préfèrent les réponses de la version
d'InstructGPT à 1,3 milliard de paramètres à celles de GPT-3, qui en compte 175 milliards, cent
fois plus [@ouyang2022instructgpt]. Le 30 novembre 2022, OpenAI présente ChatGPT, entraîné « avec
les mêmes méthodes qu'InstructGPT » [@openai2022chatgpt].

**Une récompense qu'un programme vérifie.** L'entreprise chinoise DeepSeek publie dans *Nature*,
en septembre 2025, le modèle R1. Sa première version, R1-Zero, apprend à raisonner par RL seul,
sans exemples de raisonnement écrits par des humains. La récompense se calcule par des règles. Pour
un problème de mathématiques, un programme compare la réponse finale à la bonne réponse. Pour un
problème de programmation, un compilateur fait tourner le code sur des tests fixés d'avance. Sur
l'AIME 2024 (*American Invitational Mathematics Examination*, un concours de mathématiques
américain), la part de problèmes résolus au premier essai passe de 15,6 % à 77,9 % au fil de
l'entraînement [@deepseek2025r1]. Les annexes de l'article chiffrent le calcul : 147 000 heures de
processeur graphique, soit 294 000 dollars au tarif de location de 2 dollars l'heure. Ce compte
couvre R1-Zero, la préparation des données et R1. Il exclut l'entraînement du modèle de départ,
DeepSeek-V3. En mars 2025, l'Association for Computing Machinery (ACM), société savante
d'informatique, remet son prix Turing à Andrew Barto et Richard Sutton pour avoir posé « les
fondations conceptuelles et algorithmiques » du RL [@acm2025turing].

**Ce que ces succès ont en commun.** Chacun dispose d'un monde qu'on relance sans frais : un
plateau de jeu, une liste de problèmes corrigés, des tests de programmation. Chacun reçoit aussi
une récompense qu'un programme calcule sans se tromper. Les auteurs de DeepSeek-R1 le disent
eux-mêmes : le succès du RL pur dépend d'une récompense fiable. Attribuée par un autre modèle au
lieu de règles fixées d'avance, la récompense se laisse plus facilement exploiter [@deepseek2025r1]. Même
dans ces conditions, le signal reste pauvre. Andrej Karpathy, qui a participé aux débuts d'OpenAI,
le résume en octobre 2025 : « L'apprentissage par renforcement est terrible. Il se trouve
simplement que tout ce que nous avions avant est bien pire. » Le modèle travaille parfois une
minute entière pour recevoir une seule note à la fin, appliquée ensuite à chacune de ses actions,
les bonnes comme les mauvaises : « on aspire la supervision à travers une paille »
[@patel2025karpathy]. Un apprentissage aussi bruité donne des scores qui changent d'une graine
aléatoire à l'autre. Pour séparer un progrès du hasard, il faut alors lancer chaque expérience
plusieurs fois, avec des références réglées aussi bien que la méthode. Les seize failles de 2018
décrivent ce qui arrive quand ce calcul manque.

# Les seize failles de 2018

Pineau ne se contente pas d'un reproche général. Elle montre chaque faille par un exemple, souvent
par une figure. Nous les avons relevées dans l'ordre de ses deux conférences, puis rangées en quatre
familles. Pour chacune, ce document dit ce qu'elle est, pourquoi elle fausse un résultat et ce que
Pineau en montrait. Le numéro F1 à F16 sert seulement à retrouver la faille dans les tableaux.

## Le matériel : ce qu'il faut pour refaire

**L'article publié sans son code (F1).** Un article de RL décrit sa méthode en quelques pages
d'équations et de prose. Le programme qui a produit les résultats compte des milliers de lignes,
pleines de choix que la prose ne mentionne pas. Sans ce programme, une autre équipe réécrit tout et
retombe rarement sur les mêmes chiffres. Elle ignore alors si l'écart vient de la méthode ou de sa
propre réécriture. Pineau reprend la formule de Buckheit et Donoho : l'article seul est la
publicité, le code et les instructions qui produisent les figures sont le produit. Sur les 50 articles de RL de 2018 qu'elle a
lus, 55 % donnent un lien vers leur code.

**Aucun plan pour refaire l'expérience (F2).** Donner le code ne suffit pas toujours. Il faut aussi
les réglages exacts et une idée du calcul nécessaire, sans quoi personne ne sait si l'expérience est
à sa portée. L'exemple de Pineau est AlphaGo, le programme de DeepMind qui a battu en 2016 le
champion de go Lee Sedol. L'article de *Nature* est très détaillé, elle le reconnaît, avec une
longue annexe. Sa diapositive pose pourtant la question : cela suffit-il ? Il faudrait aussi les
données, les parties d'experts, le code, les hyperparamètres, les ordinateurs et le protocole
d'évaluation. À l'oral, elle explique que les parties d'experts, le code, la recherche des
réglages et le calcul restent hors de portée des autres équipes. Une découverte qu'aucun
laboratoire extérieur n'a les moyens de refaire reste une affirmation.

**Le matériel et les logiciels, qui font partie du résultat (F3).** Le même code, lancé sur deux
machines, donne parfois deux résultats. Les cartes graphiques n'arrondissent pas les calculs de la
même façon que les processeurs. Une nouvelle version d'une bibliothèque change un réglage par
défaut. À NeurIPS, Pineau montre donc des processeurs, des cartes graphiques et une salle de
serveurs, puis inscrit deux points dans sa liste de contrôle : l'article déclare « l'infrastructure
de calcul employée » et donne son code « avec toutes ses dépendances ».

## Le réglage : hyperparamètres et références

**Les hyperparamètres de la méthode, donnés en partie (F4).** Un agent de RL dépend de dizaines de
réglages : la vitesse d'apprentissage, la taille du réseau, la longueur des épisodes, le facteur qui
pèse les récompenses futures. Un seul réglage oublié dans l'article suffit à empêcher la
reproduction : le lecteur prend la valeur par défaut de sa bibliothèque et obtient autre chose.
Pineau compte que 90 % des articles de 2018 donnent tous ceux de leur méthode.

**La façon de choisir les hyperparamètres, tue (F5).** Donner la valeur finale ne dit pas comment
on l'a trouvée. Une équipe qui a essayé cent combinaisons et gardé la meilleure n'a pas fait la
même expérience qu'une équipe qui a pris les valeurs d'un article précédent. La première a
optimisé sur son banc d'essai : son score en profite. Le lecteur a besoin du budget de
recherche dépensé pour obtenir ce chiffre : une grille de valeurs, une recherche au hasard, combien
d'essais. Seuls 20 % des articles de 2018 le disent.

**Des réglages qui changent tout et qui interagissent (F6).** Henderson et ses coauteurs changent un
seul réglage à la fois et regardent le score bouger. La taille du réseau, la fonction d'activation
(la petite formule appliquée par chaque neurone), l'échelle de la récompense avec ou sans
normalisation des couches du réseau : chaque changement déplace le résultat. Pour PPO sur
HalfCheetah, passer d'un réseau de deux couches de 64 neurones à un réseau de 400 puis 300
neurones fait tomber le score de 2 201 à −1 180. Pire, les
réglages interagissent. Le meilleur réseau pour un algorithme cesse de l'être pour un autre. Une
comparaison entre deux méthodes dépend alors des réglages choisis pour chacune.

**Des références moins bien réglées que la méthode (F7).** Cette faille découle des deux
précédentes. L'auteur d'une méthode nouvelle la règle avec soin, parce qu'il veut qu'elle marche.
Il prend souvent la référence telle quelle, avec ses valeurs par défaut. La comparaison oppose alors
une méthode réglée à une méthode qui ne l'est pas. La nouvelle gagne d'avance. Pineau compte que
60 % des articles de 2018 donnent les hyperparamètres de leurs références.

## Les graines aléatoires et la statistique

**Une mesure de performance jamais définie (F8).** « Comment mesurer la performance de la politique
apprise ? » demande Pineau. Plusieurs réponses existent. Le score à la fin de l'entraînement
récompense la méthode qui finit haut. La moyenne sur tout l'entraînement récompense celle qui
apprend vite. Le meilleur score atteint en cours de route récompense celle qui a un pic chanceux.
Ces mesures ne classent pas toujours les méthodes dans le même ordre. Un article qui ne dit pas
laquelle il emploie, ni ce que représentent ses barres d'erreur, ne se compare à aucun autre.

**Trop peu d'essais (F9).** D'une graine aléatoire à l'autre, le même programme donne des scores
très différents, nous le verrons plus loin. Avec trois essais, une moyenne dépend beaucoup du hasard
d'un seul essai. Pineau montre pourtant un tableau d'articles de 2015 à 2017 : ils lancent trois ou
cinq graines aléatoires. Aucun n'atteint dix.

**Les meilleurs essais sur N, seuls publiés (F10).** Une équipe lance dix essais, garde les cinq
meilleurs et publie leur moyenne. Chaque chiffre est vrai, mais celui qu'on publie dépasse ce que la
méthode donne en moyenne. Pineau l'illustre par un exemple construit pour l'occasion : dix courbes,
dont on ne garde que les trois meilleures. La moyenne monte. La dispersion paraît bien plus
petite qu'elle n'est. Henderson et ses coauteurs signalent que des articles publiés procèdent
ainsi.

**Même code, autre graine aléatoire : deux « algorithmes » (F11).** C'est la figure la plus célèbre
des deux conférences. Henderson et ses coauteurs entraînent dix fois le même programme sur
HalfCheetah, en changeant seulement la graine aléatoire. Ils répartissent les dix essais en deux
groupes de cinq et tracent les deux courbes moyennes : elles sont nettement séparées. Un test
statistique les déclare différentes (t = −9,09, p = 0,0016). Pineau précise sur scène que les
deux groupes ne sont pas triés : ce sont « juste cinq essais » de chaque côté. Un lecteur y verrait deux algorithmes,
l'un meilleur que l'autre. Il s'agit d'un seul programme. Le hasard seul suffit donc à fabriquer
une « amélioration » publiable.

**Aucun test statistique (F12).** Quand deux méthodes diffèrent de quelques points, la question est
de savoir si l'écart dépasse ce que le hasard des graines aléatoires produit tout seul. Un test
statistique ou un intervalle de confiance y répond. Sans eux, le lecteur juge à l'œil. La faille
précédente montre ce que vaut l'œil. Seuls 5 % des articles de 2018 appliquent un test à leurs
comparaisons.

## La portée des conclusions

**Le meilleur algorithme qui change avec la tâche (F13).** Henderson et ses coauteurs classent
quatre algorithmes sur quatre tâches du simulateur MuJoCo. L'algorithme en tête sur le guépard
cesse de l'être sur le sauteur ou sur le nageur. Un article qui conclut « notre méthode est
meilleure » à partir d'une ou deux tâches tire une conclusion générale d'un cas particulier. Pour
que la conclusion tienne, il faut plusieurs tâches et l'aveu de celles où la méthode perd.

**Deux implémentations du même algorithme qui divergent (F14).** TRPO (*Trust Region Policy Optimization*), un algorithme de 2015, existe
en plusieurs versions écrites par des équipes différentes. Henderson et ses coauteurs en comparent
trois sur HalfCheetah, avec le même réseau : elles finissent à 1 939, 834 et 205. Des choix de code
que l'article d'origine ne détaille pas, comme l'optimiseur de la fonction de valeur, font une
part du score. Un article qui compare sa méthode à « TRPO » sans dire quelle implémentation il a prise
compare en fait sa méthode à un programme anonyme.

**L'évaluation sur les conditions d'entraînement (F15).** En apprentissage automatique classique, on
évalue un modèle sur des données qu'il n'a jamais vues, parce que c'est la seule façon de savoir
s'il a appris une règle générale ou seulement retenu des exemples. Un élève qui a vu le sujet de
l'examen la veille réussit sans avoir rien compris. En RL, l'agent s'évalue souvent dans le monde
même où il s'est entraîné, avec les mêmes graines aléatoires. Pineau projette une phrase qu'elle met
en débat : « le RL est le seul cas de l'apprentissage automatique où il est acceptable de tester sur
son ensemble d'entraînement ». Puis elle propose une feuille de route : séparer les graines
aléatoires d'entraînement et de test, séparer les tâches, ajouter des fonds d'image naturels,
passer à des simulateurs photoréalistes [@zhang2018dissection; @zhang2018natural]. Seuls 10 % des
articles de 2018 évaluent sur des conditions tenues à part.

**Des bancs d'essai trop simples, faciles à apprendre par cœur (F16).** Pineau juge « ridiculement
simples » beaucoup de bancs d'essai du RL : des situations décrites par peu de nombres (MuJoCo),
peu d'actions possibles (les jeux Atari), peu de situations de départ, des transitions et des
récompenses déterministes, le tout pesant moins de 100 kilo-octets. Un agent assez gros y retient la bonne suite
d'actions sans rien comprendre du monde, comme un élève récite une table sans savoir multiplier
[@machado2018revisiting]. Un succès sur ces bancs d'essai dit alors peu de chose de la méthode.

**L'inventaire.** Le tableau ci-dessous range les seize failles avec leur source dans les
diapositives et l'instrument qui la mesure dans ce document. Les instruments sont décrits à la
section suivante.

| | La faille montrée en 2018 | Où Pineau la montre | Ce qui la mesure ici | Où nous en sommes le 24 novembre 2026 |
|:----|:-----------------------------------------|:----------------|:----------------|:----------------------|
| F1 | L'article publié sans son code | diapositive 6 à ICLR, page 29 à NeurIPS | critère Q5 | écoutée |
| F2 | Aucun plan pour refaire l'expérience, comme pour AlphaGo | diapositives 9 à 12 à ICLR | critères Q3 et X7 | écoutée en partie : le calcul se chiffre |
| F3 | Le matériel et les logiciels, qui font partie du résultat | pages 34 et 35 à NeurIPS | critères X7 et Y10 | écoutée en partie : les versions des logiciels restent rares |
| F4 | Les hyperparamètres de la méthode, donnés en partie | page 29 à NeurIPS | critère Q3 | aucun changement détectable |
| F5 | La façon de choisir les hyperparamètres, tue | page 29 à NeurIPS | critère Q6 | aucun changement détectable après correction |
| F6 | Des réglages qui changent tout et qui interagissent | diapositives 24 et 25 à ICLR | critère Y9 | écoutée |
| F7 | Des références moins bien réglées que la méthode | diapositive 25 à ICLR, page 29 à NeurIPS | critères Q4 et X4, expérience E6 | aucun changement détectable, toujours rare |
| F8 | Une mesure de performance jamais définie | diapositives 26 et 27 à ICLR | critères Y1 et Y2, expérience B3 | aucun changement détectable, mesure le plus souvent définie ; elle déplace le premier sur deux tâches sur quatre, sur une à vingt graines |
| F9 | Trop peu d'essais, trois ou cinq, jamais dix dans son tableau | diapositive 28 à ICLR | critère X1, expérience E5 | pas écoutée ; cinq graines trompent près d'une fois sur trois entre algorithmes proches |
| F10 | Les meilleurs essais sur N, seuls publiés | diapositives 29 et 30 à ICLR | critère X3, expériences E1 et E4 | rare les deux années ; la moyenne gonfle d'un tiers |
| F11 | Même code, autre graine aléatoire : deux « algorithmes » | diapositive 31 à ICLR, page 22 à NeurIPS | expériences E1 et B1 | nuancée : le t de 9 vient d'un test sur les épisodes |
| F12 | Aucun test statistique | page 29 à NeurIPS | critères Q8, X2, Y11 et Y12 | écoutée en partie : des barres, pas de test |
| F13 | Le meilleur algorithme qui change avec la tâche | diapositives 20 et 21 à ICLR | critères Y3 et Y4, expérience E2 | aucun changement détectable ; le meilleur change avec la tâche, sauf à budget égal avec vingt graines |
| F14 | Deux implémentations du même algorithme qui divergent | diapositives 22 et 23 à ICLR | critère Y5, expérience E3 | aucun changement détectable ; deux PPO indiscernables à dix graines, distincts sur deux tâches à vingt |
| F15 | L'évaluation sur les conditions d'entraînement | pages 36 à 51 à NeurIPS | critères Q7 et Y8, expérience E7 | aucun changement détectable à grille égale ; la physique modifiée renverse le classement sur Hopper |
| F16 | Des bancs d'essai trop simples, faciles à apprendre par cœur | pages 43 à 50 à NeurIPS | critères X6 et Y7 | aucun changement détectable |

: Les seize failles que Joelle Pineau a montrées en 2018 dans l'apprentissage par renforcement profond (RL), numérotées F1 à F16. Pour chacune : la diapositive de sa conférence d'ICLR (*International Conference on Learning Representations*) ou la page de son document de NeurIPS (*Neural Information Processing Systems*) qui la montre, le critère de lecture ou l'expérience qui la mesure dans ce document, puis le verdict à la date du 24 novembre 2026. Le verdict compare nos 50 articles de RL classique de 2026 à notre lecture de 50 articles de 2018, avec les mêmes grilles et les mêmes lecteurs.

# Comment nous mesurons

## Le sondage : relire les articles avec la grille de Pineau

**La grille.** Pour chiffrer les failles de 2018, Pineau avait lu 50 articles de RL publiés cette
année-là et noté, pour chacun, huit critères : l'article a-t-il des expériences, emploie-t-il des
réseaux de neurones, donne-t-il tous les hyperparamètres de sa méthode, ceux de ses références,
le lien vers son code, la façon de choisir les hyperparamètres, une évaluation tenue à part, un test
statistique ? Nous appelons ces huit critères Q1 à Q8. Nous en ajoutons sept, notés X1 à X7, tirés
de sa conférence d'ICLR : le nombre d'essais, l'incertitude rapportée, la sélection des meilleurs
essais, le réglage loyal des références, la famille de l'article, le nombre de familles de modèles
essayées, le calcul rapporté.

**Une seconde grille.** Les quinze critères laissent des failles sans mesure. Une seconde grille
de douze critères (Y1 à Y12) les complète : mesure définie, barres d'erreur définies, nombre de
tâches, tâches où la méthode perd, implémentation des références, essais exclus, versions des bancs
d'essai, test de généralisation, sensibilité aux réglages, dépendances logicielles, type
d'incertitude, outils statistiques récents. Elle a été écrite et datée du 9 novembre 2026 dans
`study/PROTOCOL.md`, avec ses règles de décision, avant toute lecture. Les agents l'ont ensuite
appliquée à tous les articles, avec une citation pour chaque décision.

**Les articles de 2026.** Nous avons pris tous les articles d'ICLR 2026, d'ICML 2026 et de NeurIPS
2025 dont le titre parle d'apprentissage par renforcement : 1 252 sur 17 836. Un premier tirage au
sort en a retenu 50. Parmi eux, 27 appliquent ce qu'ils appellent RL à de grands modèles de langue (nous les rangeons, par commodité, sous « RL de grands modèles »), 14 relèvent du
RL classique (robotique, jeux, contrôle) et 9 sont théoriques, dont 5 sans aucune expérience. Les
pourcentages de ce document se calculent sur les articles qui ont des expériences.

**Deux échantillons agrandis.** Avec 14 articles de RL classique et 12 articles de 2018, notre
première version ne détectait pas un écart de 30 points. Avant de tirer ou de lire le moindre
article de plus, nous avons écrit dans le protocole comment agrandir les deux échantillons.
Notre lecture de 2018 passe à 50 articles : aux 12 du départ s'ajoutent 38 articles tirés au sort
parmi les articles de RL d'ICML, de NeurIPS et d'ICLR 2018, les trois congrès que Pineau annonce.
Parmi ces 50 articles, 48 ont des expériences. Le RL classique de 2026 passe lui aussi à 50
articles : aux 14 du premier tirage s'ajoutent 36 articles pris dans une file, les autres articles
de 2026 rangés dans un ordre tiré au sort. Un premier tri sur le titre saute les articles qui
annoncent un modèle de langue (« LLM », « reasoning », « RLHF », « GRPO »…). Nous avons lu 70
articles de cette file. Les 36 premiers articles de RL classique, dans l'ordre du tirage, forment
l'échantillon. Les 18 articles sur les modèles de langue et les 3 articles théoriques lus avant le
dernier d'entre eux restent à part : le tri sur le titre en avait écarté beaucoup d'autres, ils ne
forment donc pas un échantillon.

**Qui lit les articles.** La lecture est confiée à des agents de modèle de langue : des
programmes qui lisent le PDF entier, annexes comprises, puis remplissent la grille. Pour qu'un agent
n'invente rien, chaque décision s'accompagne d'une citation exacte de l'article et de sa page, que
n'importe qui peut vérifier dans `study/codes/` et `study/codes_v2/`. Dix articles du premier tirage
ont été lus une seconde fois par un autre agent, qui ne voyait pas la première lecture. Avec la
première grille, les deux lectures s'accordent sur 127 décisions sur 130 (98 %). Le kappa de Cohen,
qui retire de cet accord la part due au hasard, vaut de 0,74 à 1 selon le critère. Avec la seconde
grille, sur les mêmes dix articles, l'accord est complet sur neuf critères sur douze. Il tombe à
90 % sur les essais exclus (Y6), à 80 % sur l'implémentation des références (Y5, kappa 0,52) et à
60 % sur la mesure de performance (Y1, kappa 0,31). Dix autres articles, tirés au sort parmi les
articles ajoutés, ont été lus deux fois avec les deux grilles : l'accord atteint au moins 80 % sur
chacun des 23 critères. Il est complet sur dix-sept d'entre eux. Tous ces accords se calculent sur les
lectures brutes, avant l'harmonisation décrite plus bas. Un accord entre deux machines reste un
accord entre machines. Aucun humain n'a relu les articles à l'aveugle : chaque décision cite
l'article avec sa page, si bien que chacun peut la vérifier dans `study/codes/` et `study/codes_v2/`.

**L'harmonisation.** Deux agents lisent parfois la même règle de deux façons. Avant de calculer le
moindre pourcentage, nous avons relu tous les codes, critère par critère, puis écrit les règles qui
tranchent les cas ambigus. Chacune est datée dans la liste des écarts au protocole
(`study/PROTOCOL.md`, écarts 17 à 19) : après une lecture pilote de trois articles, puis pour la
famille de l'article avant de figer l'échantillon de RL classique, enfin pour toute la seconde
grille. Cette dernière harmonisation change 80 codes, chacun avec sa raison dans
`study/overrides_v2.json`. Elle vaut pour les deux années. Les pages de projet données comme lien
vers le code ont été visitées le 9 novembre 2026 : deux ne mènent pas au code de l'article. Pour
trois critères de la première grille (les meilleurs essais gardés, le réglage loyal des références,
le calcul chiffré), nous n'avons ajouté aucune règle. Une règle nouvelle aurait touché les seuls
articles ajoutés. Les deux années auraient alors été lues avec deux grilles différentes, une faute
que nous avions déjà dû corriger une fois.

**Comparer deux échantillons.** Les 50 articles de Pineau forment eux aussi un échantillon, comme
chacun des nôtres. Avec un autre tirage, son 55 % de code en lien serait sorti entre 41 % et 68 %.
Traiter un chiffre comme exact gonflerait la sûreté de nos verdicts. Nous calculons donc l'écart
entre deux échantillons avec son propre intervalle de confiance (l'intervalle de Newcombe), puis
un test exact de Fisher, qui donne la valeur p. Quand on teste onze critères à la fois, l'un
d'eux finit par franchir le seuil par hasard : la correction de Holm relève le seuil en
conséquence. Nous l'appliquons séparément aux onze critères de la première grille et aux douze de
la seconde. Un critère « a changé » quand l'écart passe le seuil après cette correction. Le script
`study/extension_stats.py`, écrit avant de rassembler la moindre lecture des articles ajoutés,
fait tous ces calculs.

**Notre grille lit 2018 autrement que Pineau.** Le tirage de Pineau et sa façon de trancher les cas
douteux restent inconnus. Nos 48 articles expérimentaux de 2018 montrent que notre lecture diffère
de la sienne sur deux critères. Les hyperparamètres de la méthode sont tous donnés dans 55 % des
articles chez nous, contre 90 % chez elle : un écart de −35 points, de −50 à −17 avec son
intervalle, qui résiste à la correction (p = 0,001). L'évaluation tenue à part va dans l'autre
sens : 33 % chez nous, contre 10 % chez elle, soit +23 points, de +7 à +39 (p = 0,03). Les
références et le code penchent du côté des hyperparamètres, 35 % contre 60 % et 31 % contre 55 %,
sans passer la correction (p = 0,06 chacun). Notre grille est donc plus sévère que la sienne sur
ce que l'article donne, plus large sur ce qui compte comme tenu à part.

**Un verdict à grille égale.** Comparer nos articles de 2026 aux chiffres de Pineau mêlerait deux
changements : celui des pratiques et celui de la grille. Un verdict de ce document repose donc
seulement sur la comparaison à grille égale : nos 50 articles de RL classique de 2026 contre notre
lecture de 50 articles de 2018, avec les mêmes grilles et les mêmes lecteurs. Le protocole fixait
cette comparaison avant toute lecture des articles ajoutés. Les chiffres de Pineau restent montrés
comme contexte, avec cet avertissement.

## Les expériences : refaire 2018 avec les outils de 2026

**Un protocole écrit d'avance.** Le protocole des expériences (`sim/SIM_PROTOCOL.md`) date du
8 novembre 2026, avant le premier entraînement. Il fixe les algorithmes, les tâches, le nombre de
graines aléatoires et les analyses. Tout changement ultérieur s'inscrit dans une liste d'« écarts »,
avec la mention de ce que nous avions déjà vu au moment de le décider. Aucun essai n'est retiré.

**Les outils.** Les tâches de Henderson et ses coauteurs, dans leur version de 2026 : HalfCheetah,
Hopper (un sauteur à une jambe), Walker2d (un marcheur à deux jambes) et Swimmer (un nageur), dans
le simulateur MuJoCo et la bibliothèque Gymnasium 1.1.1 [@towers2024gymnasium]. Quatre algorithmes :
PPO (*Proximal Policy Optimization*) [@schulman2017ppo], écrit dans deux bibliothèques,
Stable-Baselines3 en PyTorch [@raffin2021sb3] et sa réécriture en JAX, puis SAC (*Soft Actor-Critic*)
[@haarnoja2018sac] et CrossQ, un descendant de SAC paru en 2024 [@bhatt2024crossq]. Dix graines
aléatoires par couple d'algorithme et de tâche, puis vingt pour consolider (écart 12), trente pour
l'expérience E1. L'évaluation se fait
sur des graines aléatoires jamais vues à l'entraînement, puis sur une physique modifiée (masses
multipliées par 1,2, frottement par 0,8).

**Sept expériences.** E1 entraîne trente fois PPO sur HalfCheetah, pour étudier la dispersion due
aux graines aléatoires. E2 classe les quatre algorithmes sur les quatre tâches. E3 compare les deux
implémentations de PPO. E4 mesure l'effet de garder les trois meilleurs essais sur dix. E5 chiffre
le nombre de graines aléatoires nécessaire pour retrouver le bon classement. E6 compare une référence
réglée à une référence laissée à ses valeurs par défaut. E7 mesure ce que coûte la physique modifiée.

**Le volet des grands modèles de langue.** Le vocabulaire du RL a aussi gagné les modèles d'IA générative qui écrivent du texte : on emprunte au RL certains de ses algorithmes (avec une ressemblance vague) pour affiner leurs réponses, sans agent qui agit dans un monde. On leur pose un problème de mathématiques, on vérifie la réponse et on récompense les
bonnes. Nous employons GRPO (*Group Relative Policy Optimization*,
optimisation de politique relative à un groupe), l'un des plus répandus [@shao2024deepseekmath]. Nous l'avons écrit
nous-mêmes, sur deux petits modèles ouverts, Qwen2.5 de 0,5 milliard de paramètres
[@qwen2025qwen25] et Llama 3.2 de 1 milliard [@meta2024llama32; @grattafiori2024llama3]. Chaque modèle s'entraîne deux
fois : avec la vraie récompense, puis avec une récompense tirée à pile ou face. Le protocole
(`sim/llm/LLM_PROTOCOL.md`) annonce d'avance cette petite échelle.

# Le matériel : code, réglages, calcul (F1 à F3)

Le tableau suivant rassemble, faille par faille, les critères de lecture qui servent à un verdict.
Les sections qui suivent le commentent.

| Critère de lecture | Faille | Notre lecture de 2018 | RL classique de 2026 | Écart en points, avec intervalle à 95 % |
|:--------------------------------|:------|---------------:|---------------:|-----------------:|
| Q5, le code est en lien | F1 | 31 % (15 sur 48) | 74 % (37 sur 50) | **+43 [+23, +58]** |
| Q3, tous les hyperparamètres de la méthode sont donnés | F2, F4 | 55 % (26 sur 47) | 72 % (36 sur 50) | +17 [−2, +34] |
| X7, le calcul employé est chiffré | F2, F3 | 27 % (13 sur 48) | 58 % (29 sur 50) | **+31 [+11, +47]** |
| Y10, les versions des bibliothèques sont données | F3 | 2 % (1 sur 48) | 8 % (4 sur 50) | +6 [−4, +17] |
| Q6, la façon de choisir les hyperparamètres est décrite | F5 | 26 % (12 sur 47) | 48 % (24 sur 50) | +22 [+3, +39] |
| Y9, la sensibilité à un hyperparamètre est montrée | F6 | 44 % (21 sur 48) | 80 % (40 sur 50) | **+36 [+17, +52]** |
| Q4, tous les hyperparamètres des références sont donnés | F7 | 35 % (17 sur 48) | 29 % (14 sur 49) | −7 [−25, +11] |
| X4, les références sont réglées avec le même soin | F7 | 13 % (6 sur 48) | 16 % (8 sur 49) | +4 [−11, +18] |
| Y1, la mesure de performance est définie | F8 | 79 % (38 sur 48) | 78 % (39 sur 50) | −1 [−17, +15] |
| X3, seuls les meilleurs essais sont gardés | F10 | 19 % (9 sur 48) | 14 % (7 sur 50) | −5 [−20, +10] |
| X2, une incertitude est rapportée | F12 | 63 % (30 sur 48) | 88 % (44 sur 50) | **+26 [+8, +41]** |
| Q8, un test statistique est appliqué | F12 | 6 % (3 sur 48) | 12 % (6 sur 50) | +6 [−7, +18] |
| Y12, un outil statistique postérieur à 2018 est employé | F12 | 2 % (1 sur 48) | 14 % (7 sur 50) | +12 [+1, +24] |
| Y5, l'origine du code des références est dite | F14 | 46 % (22 sur 48) | 41 % (20 sur 49) | −5 [−24, +14] |
| Q7, l'évaluation se fait sur des conditions tenues à part | F15 | 33 % (16 sur 48) | 45 % (22 sur 49) | +12 [−8, +30] |
| Y8, un test de généralisation est fait | F15 | 23 % (11 sur 48) | 34 % (17 sur 50) | +11 [−7, +28] |
| Y7, la version des bancs d'essai est donnée | F16 | 23 % (11 sur 48) | 26 % (13 sur 50) | +3 [−14, +20] |

: La grille de lecture appliquée à grille égale. Pour chaque critère : la part des articles qui le satisfont dans notre lecture de 2018, puis dans nos 50 articles de RL classique de 2026. La dernière colonne donne l'écart entre ces deux colonnes, avec son intervalle de Newcombe à 95 %. En gras, les quatre écarts qui passent la correction de Holm. Pour X3, une part plus basse est meilleure. Les chiffres de Pineau, lus avec une autre grille, viennent plus bas comme contexte. Un dénominateur plus petit que 48 ou 50 signale des articles où le critère ne s'applique pas (sans référence comparée, par exemple). Données : `study/extension_stats.json`.

**Quatre changements, à grille égale.** La figure suivante dessine la dernière colonne du tableau,
du plus grand écart au plus petit. Un intervalle qui ne croise pas la ligne zéro signale un
changement. Les quatre premiers passent aussi la correction de Holm : le lien vers le code, le
balayage d'un hyperparamètre, le calcul chiffré et l'incertitude rapportée. Deux autres
intervalles évitent zéro de justesse sans passer la correction : la façon de choisir les
hyperparamètres (Q6) et les outils statistiques récents (Y12). Pour les onze autres critères, nous
ne détectons aucun changement. Chaque intervalle s'étend sur vingt à quarante points : un
changement de dix points pourrait encore passer inaperçu.

![Écart entre nos 50 articles de RL classique de 2026 et nos 50 articles de 2018, lus avec les mêmes grilles et les mêmes agents, en points de pourcentage, critère par critère. Le point est l'écart observé, la barre son intervalle de Newcombe à 95 %. Au-dessus de zéro, la pratique est plus fréquente en 2026. Les quatre critères de gauche passent la correction de Holm pour comparaisons multiples. Pour les meilleurs essais gardés (X3), un écart négatif est un progrès.](figures/ecarts-classique.svg){width=100%}

**Les chiffres de Pineau, en contexte.** Les deux figures suivantes comparent les 45 articles
expérimentaux de notre premier tirage de 2026, grands modèles de langue compris, aux chiffres de
Pineau. Elles mêlent deux changements, celui des pratiques et celui de la grille. Trois
intervalles s'écartent nettement de zéro : les hyperparamètres de la méthode et ceux des
références, en baisse, l'évaluation tenue à part, en hausse. Les sections F2, F7 et F15 font la
part de la grille dans chacun.

![La grille de Pineau, appliquée en 2018 et en 2026, à titre de contexte. Chaque ligne est un critère de lecture. Le point de 2018 donne la part des 50 articles lus par Pineau qui satisfont le critère. Le point de 2026 donne la part dans les 45 articles expérimentaux de notre premier tirage d'ICLR 2026, d'ICML 2026 et de NeurIPS 2025, grands modèles de langue compris. Les deux points ne viennent pas de la même grille : notre lecture de 2018 trouve par exemple 55 % pour les hyperparamètres de la méthode, là où Pineau trouvait 90 %. Le test statistique, absent du dessin, passe de 5 % à 4 %.](figures/remesure-dumbbell.svg){width=100%}

![Écart entre la part des 45 articles expérimentaux de notre premier tirage de 2026 et celle des 50 articles de 2018 lus par Pineau, critère par critère, en points de pourcentage. Le point est l'écart observé, la barre son intervalle de Newcombe à 95 %, qui tient compte de l'incertitude des deux échantillons. Au-dessus de zéro, la pratique est plus fréquente en 2026. L'écart mêle le changement des pratiques et la différence entre notre grille et celle de Pineau : il sert de contexte, les verdicts viennent de la comparaison à grille égale.](figures/ecarts-pineau.svg){width=100%}

**Le code, en lien dans trois articles sur quatre (F1).** Dans le RL classique, le lien vers le
code passe de 31 % des articles de 2018 à 74 % en 2026 : un écart de 43 points, de 23 à 58 avec
son intervalle, qui résiste à la correction (p = 0,0004). La faille est écoutée. Le bilan officiel
du programme de reproductibilité de NeurIPS 2019 va dans le même sens : la part d'articles
acceptés avec du code passe de moins de 50 % à 74,4 % [@pineau2021improving]. Dans tout le premier
tirage, grands modèles de langue compris, la part vaut 67 %. Un article de RL classique sur quatre
reste une publicité sans le produit.

**Le plan pour refaire, livré en partie (F2).** Le calcul employé est chiffré dans 58 % des
articles de RL classique de 2026, contre 27 % en 2018 : +31 points, de +11 à +47, un écart qui
résiste à la correction (p = 0,02). Les hyperparamètres de la méthode sont tous donnés dans 72 %
des articles, contre 55 % en 2018 : nous ne détectons aucun changement (p = 0,58). La baisse
apparente contre les 90 % de Pineau vient de notre grille, plus sévère que la sienne. La faille
est écoutée en partie : le calcul se chiffre, le réglage complet manque encore à plus d'un
article sur quatre.

**L'infrastructure chiffrée, les versions tues (F3).** Le calcul chiffré compte aussi pour F3. Le
RL de grands modèles a fait du calcul un poste de budget à part entière [@khatri2025art] : une
seule étude de 2025 sur la croissance du RL de ces modèles a consommé plus de 400 000 heures de
processeur graphique. Les versions des bibliothèques logicielles restent rares : 4 articles de RL
classique sur 50 les donnent en 2026, contre 1 sur 48 en 2018 (critère Y10). Dans tout le premier
tirage, un seul article sur 45 les donne. La faille est écoutée en partie.

# Le réglage : hyperparamètres et références (F4 à F7)

**La façon de régler, toujours peu décrite (F4 et F5).** Dans le RL classique, les hyperparamètres
de la méthode sont tous donnés dans 72 % des articles de 2026, contre 55 % en 2018, sans changement
détectable. La façon de les choisir est décrite dans 48 % des articles de 2026, contre 26 % en
2018 : un écart de 22 points, de 3 à 39 avec son intervalle. Pris seul, cet intervalle évite zéro.
Nous testons pourtant onze critères à la fois : après la correction de Holm, l'écart ne passe
plus le seuil (p = 0,24). Nous ne détectons donc aucun changement après correction, sans pouvoir
en exclure un.

**Les réglages qui changent tout (F6).** La littérature a confirmé à grande échelle l'observation
de Henderson et ses coauteurs. En 2020, une équipe du MIT (*Massachusetts Institute of Technology*) et de Two Sigma montre que des
optimisations présentes seulement dans le code, ou décrites comme des détails, expliquent
l'essentiel de l'avantage de PPO sur TRPO [@engstrom2020implementation]. En 2021, une équipe de
Google entraîne plus de 250 000 agents pour mesurer l'effet de plus de cinquante choix
[@andrychowicz2021matters]. Les articles montrent-ils leur propre sensibilité aux réglages ? Le
critère Y9 demande si au moins un hyperparamètre de la méthode est balayé, résultat à l'appui. Dans
le RL classique, c'est le cas de 80 % des articles de 2026, contre 44 % en 2018 : un écart de 36
points, de 17 à 52, qui résiste à la correction (p = 0,004). La faille est écoutée. Le premier
tirage, grands modèles compris, donne un niveau voisin : 32 articles sur 45.

**Les références, toujours peu décrites (F7).** Les hyperparamètres des références sont tous
donnés dans 29 % des articles de RL classique de 2026, contre 35 % dans notre lecture de 2018. Les
articles qui disent avoir réglé leurs références avec le même soin que leur méthode passent de
13 % à 16 %. Nous ne détectons aucun changement : la pratique reste rare les deux années. Contre
les 60 % de Pineau, la baisse paraissait nette. Elle vient pour une part de notre grille, qui
trouve 35 % en 2018, pour l'autre des articles sur les grands modèles de langue, qui décrivent
rarement leurs références : tout le premier tirage tombe à 18 %.

**Une référence qui s'effondre (E6).** Notre expérience E6 voulait illustrer la faille. Elle oppose
PPO sur Hopper avec les valeurs par défaut de la bibliothèque à PPO avec les réglages publiés par
le recueil RL Baselines3 Zoo [@raffin2020zoo], qui font foi pour cette bibliothèque. Premier
passage : la version par défaut atteint une moyenne interquartile de 2 877 [2 268, 3 369], la
version réglée 1 003 [856, 1 146]. La moyenne interquartile (*interquartile mean*, IQM) écarte le
quart le plus bas et le quart le plus haut des essais, puis fait la moyenne du reste
[@agarwal2021precipice]. Les réglages publiés feraient trois fois moins bien que les valeurs par
défaut ? Le résultat était trop beau. En vérifiant, nous avons trouvé une erreur de notre côté :
notre code normalisait les observations avec un facteur d'actualisation de 0,99, alors que le
recueil emploie celui de l'algorithme, 0,999. Nous avons relancé la recette corrigée, dix graines
aléatoires par condition, sur Hopper dans ses versions 4 et 5. Ce diagnostic a été décidé après
avoir vu le premier résultat, ce que le protocole déclare.

**L'erreur corrigée ne change rien.** La recette corrigée obtient 1 012 [902, 1 135] sur la
version 5 contre 984 [773, 1 002] sur la version 4, celle pour laquelle le recueil a été réglé. Les
valeurs par défaut obtiennent 2 423 [1 657, 3 058] sur la version 4. La probabilité qu'un essai
corrigé batte un essai avec l'erreur vaut 0,47, autant dire le hasard. Notre erreur
était réelle, sans expliquer l'écart. Deux possibilités demeurent : la recette publiée fait
vraiment moins bien que les valeurs par défaut avec les versions actuelles des bibliothèques, ou
notre façon de l'appliquer diffère encore de celle du recueil. Pour trancher, nous avons entraîné
dix agents avec le script officiel du recueil, puis nous les avons évalués avec notre protocole,
comme le protocole le prévoyait avant ces entraînements.

**La recette publiée plafonne aussi avec le script officiel.** Les dix agents officiels obtiennent
995 [821, 1 006], autant que notre recette corrigée (984 [777, 1 002]). Les valeurs par défaut
obtiennent 2 423 [1 687, 3 058]. Un agent officiel ne bat un agent par défaut qu'avec une
probabilité de 0,09. L'écart résiste à la correction de Holm (p = 0,001). Notre façon
d'appliquer la recette n'était donc pas en cause. Avec les versions actuelles des bibliothèques,
la recette réglée du recueil fait moins bien que les valeurs par défaut sur Hopper. E6 ne montre
donc pas une référence mal réglée par ses auteurs. Elle montre qu'un réglage publié vieillit avec
les logiciels qui l'entourent et qu'un résultat trop beau se vérifie jusqu'au bout. Un seul réglage
fige le robot aujourd'hui : avec un facteur d'actualisation de 0,99 au lieu de 0,999, la recette obtient
2 649 [1 671, 3 377], devant la recette à 0,999 (p de Holm = 0,003) et à égalité avec les valeurs par
défaut ; 20 % de ses épisodes restent debout sans avancer, contre 87 % à 0,999.

# Les graines aléatoires et la statistique (F8 à F12)

**La mesure, le plus souvent définie (F8).** Le critère Y1 demande si l'article dit ce que
contient le chiffre rapporté : le score final, la moyenne des derniers épisodes, l'aire sous la
courbe d'apprentissage. Dans le RL classique, 78 % des articles de 2026 le disent, contre 79 % en
2018. Quand des barres d'erreur figurent, leur sens est défini dans 38 articles sur 44 en 2026,
contre 25 sur 30 en 2018 (critère Y2). La mesure est donc le plus souvent définie, les deux
années, sans changement détectable. Y1 reste notre critère le plus fragile : sur le premier
tirage, deux agents ne s'accordaient que sur 60 % des articles, avant que ses règles soient
précisées. Le RL de grands modèles offre un exemple de mesure qui renverse un classement. En 2025, Yang Yue et ses
coauteurs, surtout de l'université Tsinghua, comparent des modèles avant et après un RL à
récompense vérifiable. Leur mesure, le pass@k, donne la part des problèmes résolus en au plus k
tentatives. Pour une seule tentative, le modèle entraîné l'emporte. Pour un grand nombre de
tentatives, le modèle de départ obtient le meilleur score. Les auteurs en concluent que les
raisonnements du modèle entraîné existaient déjà dans le modèle de départ. La distillation, qui
fait imiter un modèle plus fort, en apporte au contraire de nouveaux [@yue2025rlvr]. Un article
qui annonce un gain sans dire combien de tentatives il compte laisse le lecteur ignorer lequel des
deux modèles gagne. Sur nos propres courbes, l'expérience B3 classe nos quatre algorithmes selon trois mesures : le
score final, le meilleur score atteint en cours de route et la moyenne de la courbe. Huit paires
d'algorithmes changent d'ordre d'une mesure à l'autre, et le premier change sur deux tâches sur
quatre. Sur HalfCheetah, la moyenne de la courbe place CrossQ devant SAC. Sur Hopper, le meilleur
score place PPO écrit en PyTorch devant PPO écrit en JAX. Aucun de ces renversements n'est établi
selon la règle du protocole : ils opposent des algorithmes proches, que dix graines ne départagent
pas. La moyenne de la courbe couvre en outre un million de pas pour PPO et 200 000 pour SAC et
CrossQ. Entre deux algorithmes proches, un article qui ne définit pas sa mesure peut donc choisir
son vainqueur.

**Toujours cinq essais (F9).** Sur 41 articles de RL expérimentaux de 2026, 20 ne disent pas
combien d'entraînements indépendants soutiennent leurs résultats. Quatre n'en ont qu'un. La
médiane des autres est cinq, la valeur la plus fréquente dans le tableau que Pineau montrait. La faille n'a pas été écoutée.
Le coût explique une part de cette économie. En 2021, Agarwal et ses coauteurs relèvent que trois à
dix essais par tâche restent la norme du RL profond : cinq essais sur plus de cinquante jeux Atari
demandent déjà plus de mille jours de calcul sur carte graphique. Sur Atari 100k, un banc d'essai
à petit budget de données, il faudrait plutôt de 50 à 100 essais pour estimer la médiane des
scores avec assez de précision [@agarwal2021precipice].
L'expérience E5 mesure sur nos essais combien de graines il faut. Pour chacune de nos 24
comparaisons entre deux algorithmes sur une tâche, nous tirons au hasard n essais parmi les dix de
chaque algorithme, 10 000 fois, et comptons la part des tirages qui retrouvent le bon ordre. La
médiane vaut 94 % avec trois graines, 97 % avec cinq et 99 % avec dix. Ce chiffre rassurant tient
aux écarts larges entre nos algorithmes. Pour les 7 comparaisons dont l'écart de moyennes reste
sous 20 %, la médiane tombe à 65 % avec trois graines, 71 % avec cinq, 77 % avec dix et 85 % avec
vingt. Avec cinq graines, un écart de cette taille se lit donc à l'envers près d'une fois sur
trois.

## Même code, autre graine aléatoire (F11)

Nous avons refait l'expérience la plus célèbre de 2018 à plus grande échelle : trente
entraînements de PPO sur HalfCheetah, un million de pas chacun, avec le même code et les mêmes
hyperparamètres. Seule la graine aléatoire change.

![Trente entraînements du même programme sur la même tâche (l'algorithme PPO, *Proximal Policy Optimization*, sur HalfCheetah, le guépard simulé). Chaque point est un essai, placé à hauteur de son score d'évaluation final. Seule la graine aléatoire change d'un point à l'autre. Moyenne 1 688, écart type 568, médiane 1 580. Vingt-sept essais finissent entre 1 138 et 1 999. Trois décollent au-delà de 3 000.](figures/e1-seeds.svg){width=100%}

**Une dispersion qui ne ressemble pas à une cloche.** L'écart type vaut 34 % de la moyenne. La
distribution s'éloigne beaucoup de la courbe en cloche : un test de Shapiro-Wilk, qui mesure cet
éloignement, donne p = 4 × 10^−7^. Trois essais sur trente décollent loin au-dessus des autres.

**Combien de fois le hasard trompe-t-il le test ?** Nous avons ensuite tiré 10 000 fois deux groupes
parmi les trente essais, puis appliqué à chaque paire le test de Welch, la version du test t de
Student qui ne suppose pas les deux variances égales [@welch1947generalization]. Puisque les deux groupes sortent du même
programme, chaque écart déclaré significatif est un faux positif.

![Part des 10 000 tirages où le test de Welch déclare différents deux groupes d'essais du même programme, au seuil de 5 %. Quand les groupes sont tirés au hasard, le test se trompe moins souvent que ce seuil. Quand on trie dix essais et qu'on oppose les cinq meilleurs aux cinq pires, il se trompe près d'une fois sur trois.](figures/e1-false-positive.svg){width=90%}

| Façon de former les deux groupes | Part des tirages déclarés différents (p < 0,05) | Écart apparent entre les moyennes, en médiane | Écart apparent dépassé une fois sur vingt |
|:-----------------------------------|----------:|----------:|----------:|
| 3 essais contre 3, tirés au hasard | 1,6 % | 17 % | 62 % |
| 5 essais contre 5, tirés au hasard | 1,2 % | 17 % | 47 % |
| 10 essais contre 10, tirés au hasard | 1,7 % | 11 % | 33 % |
| Les 5 meilleurs contre les 5 pires, sur 10 essais | 31,0 % | 42 % | non calculé |

: Expérience E1, 10 000 tirages par ligne, tous parmi trente essais d'un même programme (PPO sur HalfCheetah) qui diffèrent seulement par leur graine aléatoire. L'écart apparent rapporte la différence des deux moyennes à la plus petite des deux. Données : `sim/analysis/e1.json`.

**Le hasard trompe l'œil, le tri trompe le test.** Deux groupes de cinq essais tirés au hasard ne
trompent presque jamais le test (1,2 %). Ils trompent l'œil : leurs moyennes diffèrent de 17 % en
médiane et de 47 % une fois sur vingt, de quoi dessiner deux courbes bien séparées. Le test se
trompe quand on trie : opposer les cinq meilleurs essais aux cinq pires donne 31 % de faux
positifs.

**La statistique de 2018, hors de portée de nos essais.** Henderson et ses coauteurs testaient autre
chose que les scores finaux. Leur légende parle d'un test t moyen sur toute la courbe
d'apprentissage. Leur figure concerne TRPO [@henderson2018matters]. Les groupes n'étaient pas triés,
précise Pineau. Nous avons donc refait leur statistique sur nos trente courbes de PPO : un test de
Welch à chacun des vingt points d'évaluation, puis la moyenne. Une fois sur vingt, la valeur absolue
du t moyen dépasse 1,4 quand les groupes sont tirés au hasard, 2,5 quand on les trie. Aucun de nos
20 000 tirages n'atteint 9. Cette analyse a été ajoutée après les premiers résultats de E1, ce que
le protocole déclare.

**Avec leur algorithme, toujours pas (B1).** Deux explications restaient ouvertes : TRPO disperse
plus que PPO, ou leur calcul différait du nôtre. Nous avons écrit le plan avant tout entraînement :
trente essais de TRPO, avec ses réglages par défaut, sur la même tâche, puis trois lectures de leur
légende. TRPO disperse bien davantage : son écart type vaut 48 % de sa moyenne, contre 34 % pour
PPO. Pourtant, avec des groupes tirés au hasard, le t moyen ne dépasse 1,4 qu'une fois sur vingt,
comme pour PPO ; triés, 1,9. La troisième lecture empile les cent points des cinq courbes de chaque
groupe, comme s'ils étaient indépendants. Elle monte à 5,0 au hasard et à 6,3 triés. Aucun tirage,
dans aucune lecture, n'atteint 9. Cette lecture a un défaut plus grave : elle déclare une différence
dans 53 % des tirages au hasard, alors que les deux groupes font tourner le même code. Ni la
dispersion de TRPO ni ces trois lectures n'expliquent donc leur chiffre.

**Le calcul de 2018, retrouvé.** Leur propre p trahissait leur calcul. Un t de 9,09 avec p = 0,0016
suppose environ 3,4 degrés de liberté. Ce couple exclut la lecture des points empilés, qui en compte
près de 200 et donnerait un p minuscule. En juin 2017, Peter Henderson a d'ailleurs publié un script
au nom parlant, « de la même distribution » [@henderson2017samedist]. Il fait la moyenne des courbes
des cinq graines de chaque groupe. Puis, à chaque itération, il compare les deux groupes par un test
de Welch bâti sur la dispersion entre les épisodes d'une même itération. La dispersion entre graines,
celle que la figure devait montrer, n'entre jamais dans le test. Le script rapporte enfin la moyenne
des t et la moyenne des p. Rien ne prouve qu'il a produit leur figure, mais son nom et sa sortie le
rendent probable. Nous l'avons appliqué à nos trente essais, avec un plan écrit avant le calcul. Avec
TRPO, le t moyen dépasse 9,09 dans 38 % des tirages au hasard, et le test déclare une différence dans
43 % d'entre eux. Un chiffre en donne la raison : chez notre TRPO, l'écart type entre les épisodes
d'un même agent ne vaut que 7 % de l'écart type entre agents. Avec PPO, dont les épisodes varient
davantage, le même calcul n'atteint jamais 9. Nos épisodes d'évaluation, joués sans hasard, diffèrent
de leurs épisodes d'entraînement : l'ordre de grandeur, lui, se retrouve. Le t de 9 n'a donc demandé
aucun tri. Il vient d'un test qui compte les épisodes au lieu des graines. La faille est plus profonde
que la figure ne le disait : le hasard des graines a trompé le test même qui devait le mesurer.

Sur nos essais, le hasard des graines aléatoires trompe donc l'œil bien plus souvent que le test. La
faille reste entière pour qui compare deux courbes sans intervalle, ou traite les points d'une même
courbe comme des essais indépendants.

![Nos trente essais de PPO et nos trente essais de TRPO, comparés au chiffre publié en 2018. Pour chaque façon de répartir dix essais en deux groupes de cinq, au hasard ou triés par score final, la barre donne la valeur absolue du t moyen le long de la courbe d'apprentissage dépassée une fois sur vingt, sur 10 000 tirages. La barre des points empilés traite les cent points des courbes de chaque groupe comme des observations indépendantes, avec des groupes tirés au hasard. La barre du script de Henderson applique son calcul, qui teste la dispersion entre épisodes, à nos essais de TRPO, avec des groupes tirés au hasard. La barre de Henderson et ses coauteurs est la valeur qu'ils publient, sur leurs propres essais.](figures/e1-henderson.svg){width=85%}

**Les meilleurs sur N, rares les deux années (F10).** Dans E1, garder les trois meilleurs essais
sur dix gonfle la moyenne de 33 % (2 249 contre 1 692). Dans les articles, la pratique se voit
rarement : 14 % des articles de RL classique de 2026 la laissent voir, contre 19 % en 2018, sans
changement détectable. Dans le premier tirage, 2 articles sur 45 la laissent voir. Un article qui
garde ses meilleurs essais sans le dire échappe à notre lecture : ces parts sont des minimums.
L'expérience E4 applique la pratique à nos quatre algorithmes : chacun ne garde que ses trois
meilleurs essais sur dix. La moyenne gonfle de 32 % en médiane, de 6 % à 84 % selon l'algorithme et
la tâche. Sur 24 comparaisons, 3 changent de sens. Deux d'entre elles opposent les deux versions de
PPO : quand l'écart est faible, garder ses meilleurs essais suffit à choisir le vainqueur.

**Des barres, pas de test (F12).** La faille se coupe en deux. Rapporter une incertitude, barres
d'erreur ou bande autour de la courbe, est devenu courant dans le RL classique : 88 % des articles
de 2026 le font, contre 63 % en 2018, un écart de 26 points, de 8 à 41, qui résiste à la correction (p = 0,04), mais de peu : sans les treize articles lus en partie par un autre modèle, il ne la passe plus (p = 0,07), et il en va de même si l'on retourne les décisions jugées douteuses par la recherche contre les « non » (p = 0,07 ; voir les limites). Le type d'incertitude (écart type, erreur type, intervalle de confiance)
est nommé dans 41 des 44 articles de 2026 qui en rapportent une, contre 25 sur 30 en 2018 (critère
Y11). Le test statistique, lui, n'a pas bougé de façon détectable : 12 % des articles de 2026,
contre 6 % en 2018. Les outils statistiques apparus après 2018, comme la moyenne interquartile ou
la bibliothèque rliable d'Agarwal et ses coauteurs, passent de 2 % à 14 % des articles. Leur
intervalle évite zéro, de +1 à +24 points, sans passer la correction (p = 0,66). La faille est
écoutée en partie : les articles tracent des barres, ils testent rarement.

Le RL de grands modèles fait exception : dans le premier tirage, les articles sur les modèles de
langue rapportent rarement une incertitude (4 sur 27), alors qu'une équipe surtout basée à
Tübingen y a mesuré, en 2025, des écarts types
de 5 à 15 points de pourcentage pour un même modèle évalué avec différentes graines aléatoires
d'échantillonnage, sur de petits bancs d'essai comme AIME 2024 [@hochlehnert2025sober]. Sur les
30 problèmes d'AIME 2024, une seule réponse juste de plus déplace le score de 3,3 points.
Réévaluées dans un cadre commun, la plupart des méthodes de RL de leur étude gagnent peu, « bien en
deçà » de ce que leurs articles annonçaient. Le RL classique a connu la même réanalyse. En 2021,
Agarwal et ses coauteurs recalculent des résultats publiés sur les jeux Atari avec des intervalles
de confiance. Plusieurs améliorations annoncées s'y fondent dans l'incertitude : un algorithme,
M-IQN, se disait meilleur qu'un autre, Rainbow, alors que leurs intervalles se chevauchent
nettement. Leur article a reçu le prix de l'article remarquable de NeurIPS 2021
[@agarwal2021precipice].

![Part des articles de 2026 qui satisfont chaque critère, avec son intervalle de confiance de Wilson à 95 %. Les barres verticales montrent la plage compatible avec les 45 articles expérimentaux de notre premier tirage, qui mêle RL classique et RL de grands modèles de langue. Avec un échantillon de cette taille, un écart de moins de quinze points avec 2018 se confond avec le hasard du tirage.](figures/remesure-ic.svg){width=100%}

# La portée des conclusions (F13 à F16)

**Le classement et les implémentations (F13 et F14).** L'expérience E2 classe quatre algorithmes
sur quatre tâches. E3 compare PPO écrit en PyTorch et PPO écrit en JAX, avec les mêmes graines
aléatoires. E2 est fini : le meilleur algorithme change avec la tâche. SAC mène sur HalfCheetah, PPO écrit en
JAX sur Hopper et Swimmer, CrossQ sur Walker2d. Le changement est établi selon la règle du
protocole : SAC, en tête sur HalfCheetah, est nettement battu sur Hopper et sur Walker2d. Ce verdict résiste à la correction pour comparaisons multiples : avec les 24 intervalles rendus simultanés (Bonferroni, écart 18), 12 changements de premier restent établis, au lieu de 14. Le premier
ne bat pourtant nettement tous les autres que sur Walker2d ; sur les trois autres tâches, dix
graines ne le séparent pas de son suivant. Les budgets diffèrent : un million de pas pour PPO,
200 000 pour SAC et CrossQ. À budget égal, PPO ne mène plus sur aucune tâche ; avec vingt graines,
CrossQ mène alors sur les quatre (voir « Vingt graines aléatoires au lieu de dix », plus bas). E3 est fini : sur aucune des quatre tâches, l'une des
deux versions ne l'emporte selon la règle du protocole. Les écarts apparents sont pourtant larges.
Sur Walker2d, la moyenne interquartile vaut 2 158 avec PyTorch et 1 272 avec JAX, 41 % de moins, mais
les deux intervalles se chevauchent encore avec dix graines. Une méthode comparée à « PPO » sur
cette tâche gagnerait ou perdrait donc selon la version choisie, sans que dix graines permettent de
trancher. Les articles, eux, sont lus. Dans le RL
classique, la conclusion principale repose sur plusieurs tâches dans 41 articles sur 50 en 2026,
contre 43 sur 48 en 2018 (critère Y3). Parmi les articles à plusieurs tâches, 38 sur 41 montrent
au moins une tâche où leur méthode ne gagne pas, contre 34 sur 43 en 2018 (critère Y4). L'origine
du code des références est dite dans 41 % des articles de 2026, contre 46 % en 2018 (critère Y5).
Nous ne détectons aucun changement sur ces trois critères. Les deux premières pratiques étaient
déjà courantes en 2018, la troisième reste minoritaire. Le RL de grands modèles conclut plus
souvent sur une seule tâche : dans le premier tirage, 25 articles sur 45 seulement en comptent
plusieurs, parce que beaucoup s'entraînent sur un seul jeu de données.

**L'évaluation tenue à part, une hausse qui tient en partie à la grille (F15).** Dans le premier
tirage de 2026, 70 % des articles évaluent sur des conditions tenues à part, contre 10 % chez
Pineau : un écart de 60 points, de 42 à 73 avec son intervalle. Une partie de cet écart vient de
la grille, puisque notre lecture de 2018 trouve déjà 33 %. Le reste vient presque entier du RL de
grands modèles : 26 articles sur 27. Leurs bancs d'essai, des recueils de problèmes de
mathématiques, séparent par construction les problèmes d'entraînement et les problèmes de test. À
grille égale, le RL classique passe de 33 % à 45 %, sans changement détectable. Le test de
généralisation (critère Y8), plus exigeant, évalue sur des tâches, des dynamiques ou des données
absentes de l'entraînement. Il passe de 23 % à 34 % des articles, sans changement détectable non
plus. La faille a donc reculé surtout parce que le RL a changé de terrain. Notre grille, plus large
que celle de Pineau, explique une autre part de l'écart. Le RL classique n'a pas changé de pratique
de façon détectable.

**Ce que coûte une physique modifiée (E7).** Nos agents ont été évalués deux fois, avec des graines
aléatoires jamais vues : dans la physique de leur entraînement, puis avec des masses alourdies de 20 %
et des frottements réduits de 20 %. 12 couples d'algorithme et de tâche sur 16 perdent une part détectable de leur score. La perte
dépend de l'algorithme. Sur Hopper, PPO ne garde que 22 % de son score dans sa version PyTorch et
18 % dans sa version JAX, quand SAC en garde 64 % et CrossQ 65 %. Sur Swimmer, aucun ne perd ; SAC y gagne même 7 %. Le
classement en est bouleversé. Sur Hopper, PPO écrit en JAX, premier dans la physique
d'entraînement, finit dernier dans la physique modifiée, où CrossQ prend la tête. Sur Walker2d, SAC
passe de la dernière place à la deuxième. Ces classements comparent des moyennes interquartiles,
sans test. Un classement établi
dans la physique d'entraînement dit donc peu de chose de la robustesse : c'est ce que Pineau demandait de
mesurer en séparant l'entraînement du test.

| Tâche | Rang | Physique d'entraînement | Physique modifiée |
|---|---|---|---|
| HalfCheetah | 1 | SAC, 5 191 | SAC, 4 628 |
|  | 2 | CrossQ, 4 801 | CrossQ, 4 017 |
|  | 3 | PPO (PyTorch), 1 407 | PPO (PyTorch), 1 201 |
|  | 4 | PPO (JAX), 1 254 | PPO (JAX), 1 156 |
| Hopper | 1 | PPO (JAX), 3 064 | CrossQ, 1 302 |
|  | 2 | PPO (PyTorch), 2 877 | SAC, 751 |
|  | 3 | CrossQ, 2 302 | PPO (PyTorch), 609 |
|  | 4 | SAC, 1 308 | PPO (JAX), 525 |
| Walker2d | 1 | CrossQ, 5 414 | CrossQ, 2 352 |
|  | 2 | PPO (PyTorch), 2 158 | SAC, 922 |
|  | 3 | PPO (JAX), 1 272 | PPO (PyTorch), 653 |
|  | 4 | SAC, 1 236 | PPO (JAX), 581 |
| Swimmer | 1 | PPO (JAX), 112 | PPO (JAX), 114 |
|  | 2 | CrossQ, 110 | CrossQ, 111 |
|  | 3 | PPO (PyTorch), 107 | PPO (PyTorch), 109 |
|  | 4 | SAC, 47 | SAC, 50 |

: Le classement de nos quatre algorithmes sur chaque tâche, dans la physique de leur entraînement puis avec des masses alourdies de 20 % et des frottements réduits de 20 %. Chaque nombre est la moyenne interquartile du score final de dix graines aléatoires, sans intervalle ni test. PPO s'entraîne un million de pas, SAC et CrossQ 200 000.

**Une physique modifiée par degrés.** Ce bouleversement tient-il à une seule intensité ? Pour le
savoir, chaque politique finale a été réévaluée en ne changeant qu'une grandeur à la fois : les
masses de 0,7 à 1,3 fois, les frottements de 0,6 à 1,2 fois, selon une règle écrite avant tout
calcul (écart 12 du protocole). La perte croît avec l'écart. Sur les 16 couples, 3 perdent une part
détectable de leur score avec des masses à 0,9 fois, 9 à 1,1 fois, 12 à 1,2 fois et 11 à 1,3 fois.
Les frottements comptent moins, sauf à 1,2 fois (9 couples). Sur Hopper, PPO écrit en JAX, premier
dans la physique d'origine, n'est plus premier à 10 intensités sur 12. Ces classements restent sans
test, mais ils ne tiennent plus à une seule intensité choisie. Données : `sim/analysis/dose.json`.

**Vingt graines aléatoires au lieu de dix.** L'écart 12 du protocole, écrit le 15 novembre 2026
avant tout nouvel entraînement, ajoute les graines aléatoires 10 à 19 à nos quatre algorithmes sur
les quatre tâches, avec le même code et les mêmes réglages. Les dix premières graines restent le
résultat principal, comme annoncé : les chiffres qui précèdent sont les leurs. Les vingt graines
les confirment ou les nuancent, et nous disons chaque divergence. Le tableau les met côte à côte.

| Expérience | Dix graines (0 à 9) | Vingt graines (0 à 19) |
|:-------------------------------------|:-----------------|:-----------------|
| E2 : premier sur HalfCheetah, Hopper, Walker2d, Swimmer | SAC, PPO (JAX), CrossQ, PPO (JAX) | CrossQ, PPO (JAX), CrossQ, PPO (JAX) |
| E2 : changements de premier établis (avec Bonferroni) | 14 (12) | 10 (6) |
| E2 au budget égal : premier sur les quatre tâches | SAC, CrossQ, CrossQ, CrossQ | CrossQ, CrossQ, CrossQ, CrossQ |
| E2 au budget égal : changements de premier établis | 3 | 0 |
| E3 : tâches où une version de PPO l'emporte | 0 | 2 |
| E4 : gonflement médian, comparaisons renversées | 32 %, 3 sur 24 | graines 10 à 19 : 43 %, 3 sur 24 |
| E5 : comparaisons proches, bon ordre avec cinq graines | 7, 71 % | 8, 62 % |
| E7 : couples qui perdent, qui gagnent | 12 et 1 sur 16 | 11 et 2 sur 16 |
| B3 : renversements entre mesures (établis) | 8 (0) | 8 (0) |
| B3 au budget égal : renversements (établis) | 4 (0) | 6 (1) |
| Physique par degrés : couples qui perdent, masses à 0,9, 1,1, 1,2, 1,3 fois | 3, 9, 12, 11 | 4, 11, 12, 12 |

: Nos expériences à dix graines aléatoires, le résultat principal, puis à vingt (écarts 12 et 20 du protocole). E4 se refait à part, sur les graines 10 à 19. Au budget égal, PPO est lu à 200 000 pas, comme SAC et CrossQ. Un changement de premier est établi quand l'intervalle à 95 % de la probabilité d'amélioration exclut 0,5 ; un renversement de B3, quand cela vaut pour chacune des deux mesures, en sens contraires. Une comparaison est proche quand ses deux moyennes diffèrent de moins de 20 %. Données : fichiers `_s20`, `_r10`, `_equal` et `_equal_s20` de `sim/analysis/`.

**Ce qui tient.** Avec vingt graines, le premier change toujours avec la tâche : CrossQ mène sur
HalfCheetah et Walker2d, PPO écrit en JAX sur Hopper et Swimmer. 10 changements de premier restent
établis, 6 avec la correction de Bonferroni. Sur HalfCheetah, SAC cède la tête à CrossQ : sa
moyenne interquartile passe de 5 191 à 4 214. L'écart entre les deux n'est établi ni à dix ni à
vingt graines. Sur Hopper, CrossQ monte de la troisième à la deuxième place (2 302 puis 2 792), si
bien que l'avance de PPO écrit en JAX sur lui n'est plus établie. Le premier bat désormais
nettement tous les autres sur deux tâches, Walker2d et Swimmer. Refaite sur les graines 10 à 19,
la sélection des trois meilleurs essais sur dix gonfle la moyenne de 43 % en médiane, de 7 % à
85 %, et renverse 3 comparaisons sur 24, autant que sur les dix premières (E4). La physique modifiée
renverse toujours le classement sur Hopper, seule tâche où le premier change, et les verdicts de E7
restent les mêmes pour 14 couples sur 16. Deux changent : SAC sur Walker2d ne perd plus de façon
détectable (0,91, de 0,79 à 1,01), CrossQ sur Swimmer gagne un peu (1,03, de 1,01 à 1,04). Par
degrés, le V garde sa forme : avec des masses à 0,9, 1,1, 1,2 et 1,3 fois, 4, 11, 12 et 12 couples
perdent ; avec des frottements à 1,2 fois, 10. Sur Hopper, PPO écrit en JAX perd toujours la
première place à 10 intensités sur 12. À 1,0 fois, les réévaluations des 320 politiques retrouvent
exactement leur score final.

**Ce qui change.** Deux résultats bougent. Les deux versions de PPO se séparent (E3) :
PyTorch l'emporte sur Walker2d (2 204 contre 1 435 ; probabilité que JAX fasse mieux 0,30, de 0,15
à 0,48) et JAX sur Swimmer (115 contre 107 ; 0,79, de 0,63 à 0,91). Les écarts ressemblent à ceux de
dix graines ; les graines ajoutées resserrent les intervalles. À quarante graines, l'avance de PyTorch sur
Walker2d passe la correction de Holm (2 233 contre 1 512, p de Holm = 0,02). Échanger l'initialisation
orthogonale entre les deux programmes ne referme pas l'écart de façon établie (p de Holm de 0,23 à 0,70) : sa
cause reste inconnue. Ensuite, les comparaisons serrées
sont plus difficiles que dix graines ne le laissaient voir (E5). Le bon ordre est désormais celui
des moyennes de vingt essais, et les tirages se font parmi les vingt. Sur les 24 comparaisons, la
médiane ne bouge presque pas (93 % avec trois graines, 97 % avec cinq). Pour les 8 comparaisons
proches, elle tombe à 59 %, 62 %, 67 % et 74 % avec trois, cinq, dix et vingt graines, contre 65 %,
71 %, 77 % et 85 % à dix graines. Avec cinq graines, un écart de cette taille se lit à l'envers plus
d'une fois sur trois.

**Le budget égal, la nuance qui pèse.** PPO s'entraîne un million de pas, cinq fois plus que SAC et
CrossQ. L'écart 12 relit donc PPO à 200 000 pas, sur ses courbes d'évaluation, des scores que
personne n'avait regardés avant d'écrire la règle. À dix graines, le premier change encore : SAC
mène sur HalfCheetah, CrossQ sur les trois autres tâches, et 3 changements restent établis. À vingt
graines, CrossQ mène sur les quatre tâches et aucun changement n'est établi ; sur HalfCheetah, il ne
devance même pas SAC de façon établie. Le verdict de E2, tel qu'annoncé, tient. Mais, avec vingt graines,
le changement de premier d'une tâche à l'autre tient en bonne part au budget cinq fois plus grand de PPO : à
budget égal, le classement ne change plus avec la tâche. B3 bouge peu. À budgets inégaux, 8
paires changent d'ordre d'une mesure à l'autre, à dix comme à vingt graines, sans renversement
établi ; avec vingt graines, le premier ne change plus de mesure en mesure que sur Hopper. À budget
égal, 4 renversements à dix graines, 6 à vingt, dont 1 établi : sur Swimmer, PPO écrit en PyTorch
et SAC changent d'ordre entre le meilleur score atteint et la moyenne de la courbe. Avec vingt
graines et à budget égal, le premier ne change de mesure en mesure sur aucune tâche.

**Les bancs d'essai trop simples, sous une autre forme (F16).** Pineau réclamait la version de
chaque banc d'essai, pour qu'un résultat se refasse dans le même monde. Dans le RL classique, 26 %
des articles de 2026 la donnent pour tous leurs bancs d'essai, contre 23 % en 2018 (critère Y7) :
aucun changement détectable. Le RL de grands modèles a changé
d'échelle sans changer de risque. Seize articles sur 27 n'essaient qu'une seule famille de modèles
de langue. Or une équipe de l'université de Washington a montré en 2025 qu'une récompense tirée au
sort améliore les modèles Qwen en mathématiques, mais pas les modèles Llama ou OLMo
[@shao2025spurious]. Sur le modèle Qwen2.5-Math-7B et le banc d'essai MATH-500, la vraie
récompense fait gagner 29,1 points de pourcentage. Une récompense qui félicite une réponse fausse
fixée d'avance en fait gagner 24,1, une récompense tirée au hasard 21,4. Les auteurs l'expliquent
par un comportement que l'entraînement amplifie sans le créer : le modèle écrit son raisonnement
sous forme de code, sans l'exécuter, dans 65 % des réponses avant l'entraînement et dans plus de
90 % après un entraînement à récompense trompeuse. Ils recommandent de valider une méthode de RL sur plusieurs familles de modèles. Un résultat obtenu sur une seule famille renseigne sur cette famille,
sans rien prouver de la méthode.

**Une limite de longueur qui fausse le gain.** Notre volet GRPO a fait apparaître un piège de banc
d'essai. Les réponses du modèle sont coupées à 160 jetons, les morceaux de mots qu'il produit un à
un. Avec le modèle de départ, 23 réponses sur 32 atteignent cette limite avant de donner un
résultat. Aucune de ces réponses coupées n'est juste. Avec la vraie récompense, le modèle
apprend à finir avant la coupure, dans les dix essais. La récompense tirée au sort laisse plus de
la moitié des réponses coupées dans six essais sur neuf. Une
part du « gain » mesuré vient donc d'un détail du banc d'essai. Nous mesurons désormais la part
de réponses coupées à chaque évaluation.

![Les réponses du modèle Qwen2.5 de 0,5 milliard de paramètres, avant tout entraînement, sur les quatre problèmes de multiplication du dixième pas de notre essai pilote. Huit réponses tirées par problème. La plupart atteignent la limite de 160 jetons avant de donner un résultat et sont comptées fausses.](figures/grpo-truncation.svg){width=80%}

**Douze essais GRPO finis.** Trois graines aléatoires par modèle et par récompense, cent pas
chacun. Sur Qwen, avec la vraie récompense, la réussite au premier essai part d'environ 10 % et
finit à 36 %, 61 % et 13 % selon la graine : le même programme donne trois résultats très
différents, la faille F11 en petit. Sur Llama, elle part de 23 % à 25 % et finit à 20 %, 48 % et
25 %. Le protocole annonçait d'avance sa mesure : le gain de chaque graine, puis leur moyenne avec
un intervalle à 95 % par bootstrap. Le gain moyen vaut +26 points sur Qwen (de +2 à +51) et +7
points sur Llama (de −4 à +22). Avec trois graines, ces intervalles restent très grossiers, et
celui de Llama contient zéro : nous ne pouvons pas dire que GRPO fait progresser Llama ici. Avec la
récompense tirée au sort, la réussite tombe à 1 % ou moins dans les six essais. Sur Qwen, la part
de réponses coupées finit entre 59 % et 98 %, quand elle finit entre 0 % et 29 % avec la vraie
récompense. Sur Llama, deux essais finissent avec 99 % et 100 % de réponses coupées ; le troisième
n'en coupe que 2 % et ne donne plus aucune bonne réponse. Les plantages venaient d'un calcul GPU
coupé par macOS : trois essais Qwen ont donc tourné sur CPU, dont celui qui finit à 13 %, et nous
ne pouvons pas séparer l'effet de la graine de celui du matériel pour cet essai. Les six essais
Llama ont tourné la nuit sur GPU, et les garde-fous ont recalculé de 0 à 7 mises à jour par essai.

**Vingt essais GRPO, cinq graines aléatoires.** L'écart 14 du protocole, écrit avant tout nouvel
essai, ajoute les graines aléatoires 3 et 4 pour les deux modèles et les deux récompenses : huit
essais de plus, avec le même code et cent pas chacun. Sept atteignent le pas 100. Le huitième, Llama
avec la récompense tirée au sort et la graine aléatoire 4, s'arrête deux nuits de suite dès sa
première mise à jour, sur le garde-fou contre un gradient non fini. L'écart 16 compte ce second
échec comme un résultat : la configuration Llama à récompense tirée au sort se résume sur ses quatre
essais finis. Sur Qwen, avec la vraie récompense, les deux nouveaux essais finissent à 13 % et 0 %.
Le gain moyen sur cinq graines aléatoires tombe à +14 points, de −3 à +34 : l'intervalle contient
désormais zéro. Le gain que nous lisions sur Qwen avec trois graines aléatoires ne tient plus. Sur
Llama, les deux nouveaux essais finissent à 27 % et 33 %. Le gain moyen vaut +6 points, de −0,4 à
+15 : zéro reste dedans. Avec la récompense tirée au sort, le gain vaut −10 points sur Qwen (de −11
à −9) et −24 points sur Llama (de −24 à −23). Remplacer le gain manquant de Llama par le plus petit
gain des dix-neuf essais finis change peu (−24, de −24 à −23). Le remplacer par le plus grand, +51,
relève la moyenne à −9, avec un intervalle de −24 à +21.

**Le matériel et la graine aléatoire, mêlés sur Qwen.** Le gain de Qwen avec la vraie récompense
vient des deux essais faits sur GPU, graines aléatoires 0 et 1 : +26 et +51 points. Les trois essais
avec la vraie récompense qui ont tourné sur CPU (graines aléatoires 2 à 4) ont un gain moyen de −2
points, de −11 à +4. Les quatre essais sur CPU avec la récompense tirée au sort (graines aléatoires 1
à 4) ont un gain moyen de −11 points, de −11 à −10. Sur CPU seul, la vraie récompense n'apporte à
Qwen aucun gain détectable. Deux essais sur GPU contre trois sur CPU ne séparent pas les deux causes,
parce que le matériel a changé avec la graine aléatoire. Données : `sim/llm/results/gains_5.json` et
`extra_5.json`.

**Quarante essais GRPO, dix graines aléatoires.** L'écart 20 du protocole, écrit avant tout essai,
relance l'expérience entière : dix graines aléatoires par modèle et par récompense, sans pénalité de
répétition, tous les essais sur GPU, un pilote sur des problèmes tenus hors du test, 300 problèmes de
test et une justesse gloutonne mesurée à 512 jetons. Les 40 essais atteignent le pas 100 ; six ont
échoué une première fois et abouti à leur relance. Le contraste principal est établi pour les deux
modèles : la vraie récompense fait mieux que la récompense tirée au sort de +11 points de pass@1 pour
Qwen (de +2 à +20) et de +24 points pour Llama (de +21 à +27). Il vient de la chute sous pile ou face,
qui détruit le modèle dans les vingt essais. Sous la vraie récompense, le pass@1 ne monte pas (−4
points pour Qwen, −1 pour Llama) et la justesse gloutonne à 512 jetons baisse, de 32 % à 13 % pour
Qwen et de 70 % à 29 % pour Llama, deux baisses établies. GRPO n'apprend pas à ces petits modèles à
mieux multiplier. Données : `sim/llm/results/c7_stats.json`.

**Pourquoi la justesse gloutonne baisse, lu après coup.** L'écart 27 du protocole, écrit après les
résultats, relit les réponses gardées ; ses chiffres sont descriptifs, sans test. La récompense note des
réponses tirées à température 1. Au pas 0, sur un même problème, une réponse tirée qui donne le produit
sans poser le calcul est juste 20 points plus souvent qu'une réponse qui le pose chez Llama, 27 points
chez Qwen, en moyenne, et dans le même sens pour chacune des dix graines aléatoires. GRPO pousse donc vers la réponse directe : de 13 % à 90 % des
réponses tirées chez Llama. La réponse gloutonne de Llama posait le calcul (69,9 % de justesse) ; devenue
directe, elle ne vaut plus que le calcul de tête du modèle (28,9 %). Les deux groupes de Qwen ne diffèrent
pas au départ : pour les graines 4, 9 et 5, plus aucune réponse d'entraînement n'est juste à partir des
pas 67, 71 et 80, et sans réponse juste, GRPO n'a plus de gradient. Données :
`sim/llm/results/c7_explore.json`.

# Les remèdes : liste de contrôle et défi de reproduction

**La liste de contrôle.** Pineau ne s'arrêtait pas au constat. Elle proposait une liste de contrôle
de reproductibilité (pages 31 à 33 à NeurIPS). Pour chaque algorithme : une description claire, une
analyse de complexité, le lien vers le code et ses dépendances. Pour chaque résultat théorique :
l'énoncé, les hypothèses, la preuve. Pour chaque figure : la collecte des données, la répartition
entre entraînement, validation et test, les données exclues, la plage et la méthode de choix des
hyperparamètres, le nombre exact d'essais, la définition des statistiques et des barres d'erreur,
le matériel employé.

**Le défi de reproduction.** Elle présentait aussi le défi de reproduction d'ICLR 2018
(diapositives 37 à 43 à ICLR) : n'importe qui pouvait tenter de refaire un article soumis. Le
défi est né dans son cours de McGill, où environ 180 étudiants de master et de doctorat avaient
besoin d'un projet de fin de semestre. D'après
la conférence, 124 équipes ou personnes se sont inscrites et 95 articles ont été choisis. Parmi les
participants qui ont répondu au sondage, 54,5 % en ont reproduit une partie, 32,7 % l'essentiel.
Sur 26 auteurs qui ont répondu, 61 % comptaient mettre à jour leur soumission. Pour 22 % des
participants, l'exercice a été très difficile. Enfin, 79 % des 28 auteurs interrogés voulaient
voir leur article de 2019 passer par le même examen.

**Ce que la liste a changé.** La liste de contrôle a gagné l'institution : NeurIPS l'impose depuis
2019 [@pineau2021improving]. Notre grille dit ce qui a changé depuis dans les articles de RL classique. Le
lien vers le code, le calcul chiffré, le balayage d'un hyperparamètre et les barres d'incertitude
ont progressé. Le test statistique, des références réglées et décrites avec soin, l'évaluation
tenue à part et la version des bancs d'essai n'ont pas bougé de façon détectable. Notre sondage ne
dit pas si la liste en est la cause : un autre audit voit la part du code publié monter avant les
listes de contrôle [@coakley2026shift].

**Ce que les auteurs déclarent.** Chaque article de NeurIPS joint la liste remplie par ses auteurs.
Nous avons relevé leurs réponses à quatre questions dans la version des actes des 30 articles de
NeurIPS 2025 que nous avions lus, puis nous les avons confrontées à notre lecture, avec un plan écrit
avant l'extraction. La question sur la signification statistique se contente de barres d'erreur
« ou d'une autre information appropriée ». Les 18 articles qui y répondent oui n'appliquent aucun
test : la liste ne demande pas le test et les articles ne le font pas. Sur le code, 5 articles sur
22 répondent oui sans lien vers leur code, dont 4 sans lien même dans la version des actes. Trois
l'écrivent dans leur propre justification : le code sera publié plus tard. Sur le calcul, 6
articles sur 21 répondent oui sans chiffrer de temps de calcul, que la question demande pourtant.
Une case cochée ne garantit donc pas la pratique qu'elle nomme.

**La trajectoire, année par année.** Un avant-après sur deux points ne dit pas quand le changement
a eu lieu. Nous avons donc lu 20 articles de RL classique par année d'ICML et de NeurIPS en 2019,
2020, 2022 et 2024, tirés au hasard et lus avec les deux grilles, annexes comprises, selon un plan
écrit avant le tirage. ICLR manque à ces quatre années : son site refuse les téléchargements
automatiques. Dix de ces articles, tirés au hasard, ont été relus à l'aveugle par un autre agent :
les deux lectures concordent sur les dix articles pour les cinq critères du tableau. Sur chacun des 23
critères, elles concordent à 80 % au moins.

| Pratique | 2018 | 2019 | 2020 | 2022 | 2024 | 2026 |
|:---------------------------------|----:|----:|----:|----:|----:|----:|
| Q5, le code est en lien | 31 % | 60 % | 50 % | 70 % | 75 % | 74 % |
| Y9, la sensibilité à un hyperparamètre est montrée | 44 % | 35 % | 45 % | 60 % | 85 % | 80 % |
| X7, le calcul est chiffré | 27 % | 30 % | 40 % | 40 % | 55 % | 58 % |
| X2, une incertitude est rapportée | 63 % | 80 % | 85 % | 95 % | 100 % | 88 % |
| Q8, un test statistique est appliqué | 6 % | 5 % | 10 % | 10 % | 25 % | 12 % |

: Part des articles de RL classique qui remplissent chaque critère, par année. 2018 : notre lecture de 48 articles ; 2019 à 2024 : 20 articles d'ICML et de NeurIPS par année ; 2026 : nos 50 articles. Avec 20 articles, une part a une incertitude d'environ vingt points de part et d'autre. Données : `study/trajectory.json`.

Les quatre pratiques montent de façon régulière : la tendance passe nettement la correction de Holm
pour chacune. Aucun saut net n'apparaît juste après la liste de contrôle de 2019 : de 2018 à
2019-2020, aucun écart ne passe la correction. Seul le balayage d'un hyperparamètre monte
nettement plus tard, de 40 % en 2019-2020 à 73 % en 2022-2024. Le test statistique ne montre aucune
tendance. Ces séries décrivent une hausse lente, commencée avant la liste ou avec elle ; elles ne
disent pas ce qui l'a causée.

**Sept questions pour lire une annonce de RL.** La liste de contrôle s'adresse aux auteurs. Le
lecteur d'un article, d'un communiqué ou d'une démonstration en tire sept questions, qui ne
demandent pas de savoir programmer. Chacune renvoie aux failles qu'elle détecte.

- Combien de graines aléatoires ? Avec moins de cinq essais, ou avec « les meilleurs essais », le
  résultat dit peu de chose (F9 et F10).
- Quelle incertitude ? Une moyenne sans intervalle de confiance ni bande autour de la courbe ne
  permet pas de juger un écart (F11 et F12).
- Quelle référence, réglée comment ? Si la méthode a reçu un mois de réglages et la référence ses
  valeurs par défaut, l'écart mesure le mois de réglages (F7).
- Combien de tâches, combien de familles de modèles ? Un résultat obtenu sur une seule tâche avec
  un seul modèle de départ vaut pour ce couple-là (F13 et F16).
- Évalué où ? Un agent jugé sur les situations de son entraînement a pu les apprendre par cœur
  (F15).
- Quel code ? Sans code publié, le lecteur ignore ce que l'article a vraiment fait (F1 et F14).
- Quel calcul ? Un résultat dont personne d'autre ne peut payer le calcul ne se reproduit pas
  (F2 et F3).

# Travaux voisins

**Personne n'a refait cette mesure.** Nous avons cherché le 9 novembre 2026 sur arXiv, OpenReview
et dans les actes des congrès. À notre connaissance, aucun travail ne réapplique la grille de Pineau
à des articles de RL récents en la calibrant sur 2018. Aucun ne refait le protocole de Henderson et
ses coauteurs avec les algorithmes de 2026 sous un protocole écrit d'avance. Les pièces voisines
existent : elles situent notre apport.

**Les audits de la littérature.** En 2018, Gundersen et Kjensmo notent 400 articles des congrès IJCAI
et AAAI sur la documentation des méthodes, des données et des expériences [@gundersen2018state].
En 2026, Coakley et ses coauteurs suivent 56 800 articles de cinq congrès d'intelligence
artificielle de 2014 à 2024 : la part qui partage code et données passe de 11 % à 64 %. La hausse
commence avant les listes de contrôle [@coakley2026shift]. Magnusson et ses coauteurs mesurent
l'effet de la liste de contrôle des congrès de traitement automatique des langues
[@magnusson2023nlpchecklist]. En RL, l'audit le plus proche est celui de Gorsane et ses coauteurs :
75 articles de RL coopératif à plusieurs agents, de 2016 à 2022, dont environ un tiers ne quantifie
aucune incertitude [@gorsane2022marl]. Aucun de ces audits ne cible le RL à un seul agent, ni la
grille de 2018.

**La méthode statistique.** Colas et ses coauteurs calculent combien de graines aléatoires il faut
pour détecter un écart donné [@colas2018seeds]. Jordan et ses coauteurs discutent la mesure
elle-même [@jordan2020evaluating], puis le coût en calcul d'une comparaison rigoureuse
[@jordan2024position]. Agarwal et ses coauteurs apportent la
moyenne interquartile et des intervalles calculés par rééchantillonnage [@agarwal2021precipice].
Patterson et ses coauteurs en font un guide [@patterson2024empirical]. Eimer et ses coauteurs
réclament le même budget de réglage pour les références que pour la méthode
[@eimer2023hyperparameters]. Ces travaux disent quoi faire. Notre sondage mesure si la communauté
le fait.

**Les expériences refaites.** Islam et ses coauteurs précèdent Henderson sur les mêmes tâches
[@islam2017reproducibility]. Lynnerup et ses coauteurs refont des algorithmes sur un vrai bras
robotique [@lynnerup2020survey]. Bjorck et ses coauteurs montrent, pour le contrôle à partir d'images,
qu'une part de la variance entre graines aléatoires vient d'essais qui échouent tôt par instabilité
numérique. Une normalisation de l'avant-dernière couche du réseau la réduit
[@bjorck2022variance].

**Le RL de grands modèles.** Hochlehnert et ses coauteurs réévaluent des modèles de raisonnement et
trouvent de forts écarts d'une graine aléatoire d'échantillonnage à l'autre
[@hochlehnert2025sober]. Chandak et ses
coauteurs relèvent, dans un billet non relu par des pairs, des modèles de départ sous-évalués dans
sept articles [@chandak2025incorrect] : l'équivalent moderne des références mal réglées de 2018.
Shao et ses coauteurs montrent la récompense tirée au sort qui « marche » [@shao2025spurious]. Notre
volet GRPO illustre ce dernier résultat sans prétendre le découvrir.

**Notre apport.** Il vient de la combinaison : une mesure avant et après sur la grille d'origine,
complétée par une seconde grille et comparée à notre propre lecture de 2018 à grille égale, les expériences de 2018 refaites avec les outils de
2026 sous un protocole écrit d'avance, enfin un pont vers le RL de grands modèles.

# Ce que nous en retenons

**Écoutée en partie, sans règle simple.** À grille égale, quatre pratiques ont changé dans le RL
classique : le lien vers le code, le calcul chiffré, le balayage d'un hyperparamètre, les barres
d'incertitude. Ces hausses tiennent quand on sépare les articles selon leur provenance ou selon
leur conférence et quand on retire tour à tour chacun des lecteurs. Le
test statistique, des références réglées et décrites avec le même soin que la méthode, l'évaluation
tenue à part et les versions données n'ont pas bougé de façon détectable.

**Une lecture retirée.** Une version antérieure de ce document en tirait une lecture : Pineau
aurait été écoutée là où l'écouter ne coûtait presque rien. Nous l'avons mise à l'épreuve, avec un
plan écrit avant le calcul. Trois évaluateurs, qui ignoraient nos résultats, ont noté chaque
pratique selon son coût pour l'auteur et selon le risque qu'elle fait courir à sa conclusion. Ils
s'accordent entre eux, mais leurs notes ne prédisent pas les écarts : la corrélation de Spearman
vaut +0,16 pour le coût et −0,04 pour le risque, rien qui se distingue du hasard. Le balayage d'un
hyperparamètre, jugé coûteux, a progressé. Les versions des bancs d'essai et des dépendances,
jugées presque gratuites, n'ont pas bougé. Nous retirons donc cette lecture. L'évaluation tenue à part a
progressé ailleurs, dans le RL de grands modèles, dont les recueils de problèmes ont un jeu de test
par construction.

**Le hasard trompe l'œil, nos choix trompent le test.** Sur nos essais de PPO, les graines
aléatoires fabriquent des écarts visibles. Ce sont nos choix, trier et
garder les meilleurs, qui changent ces écarts en faux positifs. Le t de 9 de 2018 vient d'un autre
choix : un test qui compte les épisodes au lieu des graines. Nous en tirons trois consignes : ne
jamais trier les graines aléatoires, montrer un intervalle à côté de chaque courbe, tester sur les
graines et non sur les épisodes.

**La grille s'applique d'abord à soi.** Dans E6, nous avons trouvé une erreur dans notre propre
code, puis constaté qu'elle n'expliquait rien. Notre premier indicateur GRPO mesurait une limite de
longueur. Nous avons trouvé ces deux pièges parce que le protocole était écrit d'avance et que nous avons vérifié les résultats
surprenants avant de les publier. C'était le conseil de Pineau en 2018 : être aussi critique envers
ses bons résultats qu'envers ses mauvais.

# Limites

**Ce qui affaiblit le sondage.** Nous les listons pour qu'aucun lecteur n'ait à les chercher.

- Les articles sont lus par des agents de modèle de langue. Chaque décision cite l'article. Deux
  agents s'accordent sur au moins 80 % des articles pour chaque critère, à une exception près.
  Aucun humain n'a relu à l'aveugle ; les citations permettent à chacun de vérifier chaque décision.
- Tous les lecteurs sont des copies du même modèle (`claude-opus-5-5`) ; deux ont fini sur un
  modèle voisin (`claude-opus-5`) pour treize articles. L'accord des doubles lectures mesure donc
  la stabilité de ce modèle, non l'accord de deux lecteurs indépendants. La consigne exacte, le
  modèle et les dates de chaque lecteur sont publiés (`study/readers/`). Sans les treize articles,
  les verdicts tiennent, sauf l'incertitude rapportée (X2), qui ne passe plus la correction de
  Holm (p = 0,07).
- Un « oui » s'appuie sur une citation, un « non » sur rien. Nous avons donc confronté chaque
  « non » des critères des verdicts au texte de l'article, avec des mots-clés fixés d'avance, puis
  fait juger chaque extrait trouvé par un arbitre qui ne voyait ni l'article ni l'année. Sur 377
  décisions « non », 10 passent à « oui » (2 en 2018, 8 en 2026) et aucun verdict ne change. Si
  l'on retourne aussi les 24 décisions jugées douteuses, l'incertitude (X2) et la sensibilité (Y9)
  passent juste au-dessus du seuil (p = 0,07 et p = 0,05). Données : `study/falsify_no.json`.
- L'exception est la mesure de performance (Y1), notre critère le plus fragile : 60 % d'accord sur
  le premier tirage, avant que ses règles soient précisées. Le verdict de F8 se lit avec cette
  réserve.
- Notre grille lit 2018 autrement que Pineau. Nos comparaisons avec ses chiffres servent de
  contexte, jamais de verdict.
- L'échantillon de RL classique de 2026 passe par un tri sur le titre. Un article de RL classique
  dont le titre contient « reasoning », « preference » ou « math » n'a pas pu y entrer. Les 9
  articles d'ICLR 2026 en tête de la file, injoignables le 9 novembre 2026 sur le site des actes,
  ont été sautés.
- Pour trois critères de la première grille (X3, X4 et X7), nous n'avons ajouté aucune règle
  d'harmonisation, afin de lire les deux années avec la même grille. Les cas limites relevés,
  comme un calcul réduit au temps d'inférence ou des graines ratées écartées, restent codés comme
  le lecteur les a lus.
- Avec 50 articles de chaque côté, un changement de dix points peut encore passer inaperçu.
- La population a changé : 27 articles du premier tirage de 2026 sur 50 traitent de grands
  modèles de langue, une famille absente en 2018. Nos verdicts valent pour le RL classique.
- Le filtre de titre (« reinforcement learning », « RL », « policy optimization »…) rate les
  articles de RL dont le titre ne le dit pas, en 2018 comme en 2026. Nous l'avons mesuré pour 2026,
  avec un plan écrit d'avance : sur 400 articles tirés hors du filtre, 25 ont un résumé qui parle de
  RL, soit environ 1 037 articles manqués (de 708 à 1 503), 45 % de l'ensemble. C'est un majorant :
  la règle, mécanique, compte aussi des faux positifs, comme un article où « RL » désigne
  l'apprentissage de représentations. Lus avec les deux grilles, 20 de ces articles ressemblent au
  premier tirage de 2026 : le code en lien dans 60 % d'entre eux (67 % dans le tirage), une
  incertitude dans 50 % (47 %). 13 traitent des grands modèles de langue ; les 7 de RL classique
  sont trop peu nombreux pour éprouver nos verdicts.
- Les trois évaluateurs du coût et du risque de chaque pratique sont des agents de modèle de langue, de trois tailles différentes. Leur accord entre eux ne garantit pas qu'un chercheur noterait de même.
- Les articles de 2026 ont été lus surtout dans leur version arXiv (45 articles de RL classique sur 50), ceux de 2018 dans les actes des conférences. Une version arXiv est parfois plus longue ou plus récente que celle des actes. Avec 5 articles seulement lus sur le site d'une conférence, nous ne pouvons pas mesurer l'effet de cette différence.
- Le tirage de Pineau en 2018 reste inconnu. Nos comparaisons avec ses chiffres supposent
  un tirage comparable au nôtre.

**Les limites des expériences.** Le sondage couvre les seize failles.
Toutes les expériences annoncées sont faites, la consolidation à vingt graines aléatoires
comprise. E1 et B1 se limitent à une seule tâche (HalfCheetah) et
à deux algorithmes (PPO et TRPO). Le volet GRPO reste une illustration
sur des modèles de 0,5 et 1 milliard de paramètres, loin d'une réplication de Shao et ses
coauteurs.

# Reproductibilité

Le code, les protocoles, les journaux d'évaluation et les scripts d'analyse se trouvent dans
`study/`, `sim/` et `sim/llm/`. Le script `docs/figures/build.py` régénère toutes les figures à
partir des fichiers de résultats. L'environnement logiciel est figé dans `sim/requirements.lock`.
