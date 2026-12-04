# Learn Git with Snake

A tiny turn-based Snake game in Python, built in four small commits. It's the follow-along code for the Pro Scientia video **"AI can use Git for you. Here's why you still need to learn it"** (Skills for the AI Era #2).

*Español más abajo.*

## What you need

- **Git:** https://git-scm.com/downloads (check with `git --version`)
- **Python 3:** https://www.python.org/downloads/ (no extra packages)

Run the game with `python snake.py` (or `python3 snake.py`). Type `w`, `a`, `s` or `d`, then press Enter. `q` quits.

## How this repository is organised

Each step from the video is one commit. A branch with the same name points at it, so you can jump straight to it:

| Branch | Commit | What it adds |
|---|---|---|
| `step-1` | Draw the board and the snake | The board and a snake that doesn't move yet |
| `step-2` | Move with w/a/s/d | Turn-based movement |
| `step-3` | Food, growing and a score | Food `*`, growing, score |
| `step-4` | Game over at walls and self | Game over when you hit a wall or yourself |

After that, `main` adds a `.gitignore` (so a `.env` file with secrets is never committed). The branch `wrap-walls` holds the experiment from the video: the snake wraps around the walls instead of dying.

## Two ways to follow along

**1. Build it yourself (recommended).** Make an empty folder, then copy each step in from this repository and commit it:

```
mkdir snake
cd snake
git init
git add snake.py
git commit -m "Draw the board and the snake"
```

**2. Clone this repository and explore it:**

```
git clone https://github.com/buyu151/learn-git-with-ai.git
cd learn-git-with-ai
git log --oneline --all
git switch step-1
python snake.py
git switch main
```

## Every command from the video

**Start and save**

```
git --version
git init
git config user.name "Your Name"
git config user.email you@example.com
git status
git add snake.py
git commit -m "Draw the board and the snake"
git log --oneline
git diff
git commit -am "Move with w/a/s/d"
```

**Keep secrets out:** put `.env` in a file called `.gitignore`, then

```
git add .gitignore
git commit -m "Ignore secrets"
```

**Branches: let an agent experiment safely**

```
git switch -c wrap-walls
git commit -am "Wrap around the walls"
git switch main
git merge wrap-walls
git branch -d wrap-walls
```

To try the merge with this repository: `git switch main`, then `git merge wrap-walls`.

**The rescue kit**

```
git status --short
git restore snake.py          # throw away changes you haven't committed
git revert --no-edit HEAD     # undo the last commit with a new commit
git reset --hard HEAD~3       # careful: moves back 3 commits
git reflog                    # find "lost" commits
git reset --hard HEAD@{1}     # go back to where you were
```

**Share it**

```
git remote add origin https://github.com/YOUR-NAME/YOUR-REPO.git
git push -u origin main
git clone https://github.com/YOUR-NAME/YOUR-REPO.git
git pull
```

## Homework

Clone the game, break it on purpose, and rescue it. Then tell us in the video comments which rescue you used.

---

# Aprendé Git con la víbora

Un jueguito de la víbora por turnos en Python, armado en cuatro commits chicos. Es el código para seguir el video de Pro Scientia **"La IA usa Git por vos. Por qué igual tenés que aprenderlo"** (Habilidades para la era de la IA #2).

## Qué necesitás

- **Git:** https://git-scm.com/downloads (fijate con `git --version`)
- **Python 3:** https://www.python.org/downloads/ (sin paquetes extra)

Corré el juego con `python snake.py` (o `python3 snake.py`). Escribí `w`, `a`, `s` o `d` y apretá Enter. `q` sale.

## Cómo está organizado

Cada paso del video es un commit, con una rama del mismo nombre para saltar directo a él: `step-1` (el tablero y la víbora), `step-2` (moverse con w/a/s/d), `step-3` (comida, crecer y puntaje), `step-4` (game over contra las paredes o contra vos mismo). Después, `main` suma un `.gitignore` para que un archivo `.env` con secretos nunca se suba. La rama `wrap-walls` tiene el experimento del video: la víbora atraviesa las paredes en vez de morir.

## Para seguirlo

Lo mejor es armarlo vos: hacé una carpeta vacía, copiá cada paso desde este repositorio y hacé tu commit. También podés clonarlo y explorarlo:

```
git clone https://github.com/buyu151/learn-git-with-ai.git
cd learn-git-with-ai
git log --oneline --all
git switch step-1
python snake.py
git switch main
```

## Todos los comandos del video

```
git --version                          # ¿está instalado Git?
git init                               # empieza el cuaderno de laboratorio
git config user.name "Tu Nombre"
git config user.email vos@ejemplo.com
git status                             # ¿qué cambió?
git add snake.py                       # preparar el cambio
git commit -m "Draw the board and the snake"
git log --oneline                      # la historia
git diff                               # qué líneas cambiaron
git commit -am "Move with w/a/s/d"

git add .gitignore                     # .env adentro: tus secretos nunca se suben
git commit -m "Ignore secrets"

git switch -c wrap-walls               # rama nueva para experimentar
git commit -am "Wrap around the walls"
git switch main
git merge wrap-walls
git branch -d wrap-walls

git status --short
git restore snake.py                   # tirar cambios sin commit
git revert --no-edit HEAD              # deshacer el último commit con un commit nuevo
git reset --hard HEAD~3                # cuidado: vuelve 3 commits atrás
git reflog                             # encontrar commits "perdidos"
git reset --hard HEAD@{1}              # volver a donde estabas

git remote add origin https://github.com/TU-USUARIO/TU-REPO.git
git push -u origin main
git clone https://github.com/TU-USUARIO/TU-REPO.git
git pull
```

## Tarea

Cloná el juego, rompelo a propósito y rescatalo. Después contanos en los comentarios del video qué rescate usaste.

---

Made by [Pro Scientia](https://proscientia.ai). MIT licence: use it however you like.
