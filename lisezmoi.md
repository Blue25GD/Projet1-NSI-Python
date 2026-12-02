# Projet répertoire téléphonique NSI - MONNIER Thibault et POPESCU Alexandru

## Fonctionnalités

- Associer un numéro de téléphone à un nom dans un lien 1:1.
- Récuperer le numéro de téléphone à partir du nom qui lui est associé.

## Mode d'emploi

### Python

Lancement:
```
python3 main.py
```

Suivre les instructions précisées dans le programme.

### C++

Fonctionne sur Linux et MacOS. Il faut cependant installer `cmake`, `llvm`, `clang`, `clang++`, ainsi que toutes les dépendances de `ankerl::unordered_dense`

```
git clone git@github.com:Blue25GD/projet1-nsi.git
chmod +x *.sh
./build.sh
./run.sh
```

## Difficultés rencontrées

Implémentation de multithreading en c++: race conditions, segfaults...

## Limitations

Ne peut pas supprimer d'éléments insérés dans la base de données.
Prend que des noms alpha et numéros de téléphones numériques (pas de +, limitation uniquement sur la version c++).

## Améliorations possibles

Possibilité de supprimer des éléments de la liste
Améliorations de performance : séparation du main thread et de l'interface.

# Performance

Testé sur un Macbook Air M2 2022, 16 Go Mémoire (3.5GHz). 10^6 Entrées et sorties, soit 2 million en total.

## Python

```
python3 /Users/alex/PycharmProjects/Projet1-NSI-Python/main.py < write_test.txt   55.11s user 8.49s system 94% cpu 1:07.47 total
python3 /Users/alex/PycharmProjects/Projet1-NSI-Python/main.py < read_test.txt  152.55s user 14.81s system 92% cpu 3:00.05 total
```

## C++

```
alex@Mac projet1-nsi % ./benchmark.sh 
[INFO] Building project...
ninja: no work to do.
[INFO] Running write benchmark...
real	0m0.354s
user	0m0.319s
sys	0m0.122s
[INFO] Running read benchmark...
real	0m0.285s
user	0m0.221s
sys	0m0.080s
```
Le C++ est nettement plus rapide que Python : environ 191 fois pour l'écriture et 632 fois pour la lecture. Au total, le programme C++ est environ 400 fois plus rapide, ce qui illustre la différence de performances entre les deux langages.