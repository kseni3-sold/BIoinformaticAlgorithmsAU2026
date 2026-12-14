# Homework 1

ФИО: Солдаткина Ксения Константиновна

Группа: 402

## Выполненные задачи

- `reverse_complement.py` — построение обратного комплемента последовательности ДНК.
- `neighbors.py` — построение окрестности последовательности с заданным расстоянием Хэмминга.
- `frequent_kmers.py` — поиск наиболее часто встречающихся k-меров.

## Использованные команды

В ходе выполнения домашнего задания использовались следующие команды Git.

### 1. Создание и переключение веток

```bash
git switch -c HW1
git branch testing
git switch testing
git switch HW1
```

### 2. Добавление файлов и создание коммитов

```bash
git add README.md
git commit -m "Add HW1 README"

git add reverse_complement.py
git commit -m "Add reverse complement function"

git add README.md
git commit -m "Add Git command reference"

git add neighbors.py
git commit -m "Add neighborhood functions"

git add frequent_kmers.py
git commit -m "Add frequent k-mer search"
```

### 3. Слияние веток и отмена изменений

```bash
git merge --no-ff testing -m "Merge testing into HW1"

git revert -m 1 adf1064

git merge --no-ff testing -m "Merge updated testing into HW1"

git revert db2cb7b
```

### 4. Просмотр состояния репозитория и истории

```bash
git status
git branch
git log --oneline
git log --graph --oneline --all
git show --stat adf1064
git show --stat db2cb7b
git show --stat 14dae14
git diff
```

### 5. Отправка изменений на GitLab

```bash
git push -u origin HW1
git push -u origin testing
git push origin --delete testing
```

## Branching and revert

В ходе выполнения домашнего задания использовались две ветки: `HW1` и `testing`. Ветка `HW1` предназначалась для основной версии домашнего задания, а в ветке `testing` выполнялась разработка и добавление отдельных алгоритмов.

### Первое слияние веток

В ветке `testing` был добавлен файл `neighbors.py` (коммит `d37e4d5`).

После этого ветка `testing` была слита с веткой `HW1` с помощью команды:

```bash
git merge --no-ff testing -m "Merge testing into HW1"
```

В результате появился коммит слияния `adf1064` (`Merge testing into HW1`). Ветка `HW1` получила файл `neighbors.py`. Согласно результатам `git show --stat adf1064`, слияние добавило 41 строку в этот файл.

### Отмена первого слияния

Для отмены первого слияния была использована команда:

```bash
git revert -m 1 adf1064
```

В результате появился коммит `db2cb7b` (`Revert "Merge testing into HW1"`).

Команда `git revert -m 1` отменила изменения, внесённые слиянием относительно первого родителя — коммита `5eeb42c`. Файл `neighbors.py` был удалён из ветки `HW1` (41 строка удалена).

При этом коммит слияния `adf1064` не был удалён из истории Git. Вместо этого был создан новый коммит, отменяющий его изменения.

### Повторное слияние

Позже в ветке `testing` был добавлен файл `frequent_kmers.py` (коммит `a7c1e05`).

Затем было выполнено повторное слияние ветки `testing` с `HW1`:

```bash
git merge --no-ff testing -m "Merge updated testing into HW1"
```

Появился коммит `b2e30e3` (`Merge updated testing into HW1`).

В результате в `HW1` появился `frequent_kmers.py`, однако `neighbors.py` не восстановился.

Причина заключается в особенностях работы Git с историей слияний. Команда `git revert` отменяет изменения в содержимом файлов, но не удаляет исходный коммит слияния из истории. Git по-прежнему учитывал коммит `adf1064` как уже слитый. Поэтому при повторном слиянии он не применил изменения из этого коммита заново. Новые изменения, представленные коммитом `a7c1e05`, были добавлены, поскольку ранее в `HW1` их не было.

### Восстановление изменений

Для восстановления файла `neighbors.py` была отменена сама операция отмены первого слияния:

```bash
git revert db2cb7b
```

В результате появился коммит `14dae14` с сообщением `Reapply "Merge testing into HW1"`.

Этот коммит отменил действие `db2cb7b` и восстановил изменения первого слияния. Согласно результатам `git show --stat 14dae14`, в `HW1/neighbors.py` снова были добавлены 41 строка.

Таким образом, итоговая версия ветки `HW1` содержит результаты обоих этапов разработки:
- `neighbors.py` — восстановлен после отмены первого слияния;
- `frequent_kmers.py` — добавлен при повторном слиянии.

### Итоговая история коммитов

| Коммит | Описание |
|---|---|
| `040f241` | Добавление функции обратного комплемента |
| `5eeb42c` | Добавление справки по командам Git |
| `d37e4d5` | Добавление функций построения окрестности |
| `adf1064` | Первое слияние `testing` в `HW1` |
| `db2cb7b` | Отмена первого слияния |
| `a7c1e05` | Добавление поиска частых k-меров |
| `b2e30e3` | Повторное слияние `testing` в `HW1` |
| `14dae14` | Восстановление изменений первого слияния |