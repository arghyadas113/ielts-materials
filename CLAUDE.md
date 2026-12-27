# Repository layout

- `dictionary/index.html` + `dictionary/version.json`: IELTS Vocabulary Dictionary (offline copy). Its updater uses SRC `https://raw.githubusercontent.com/arghyadas113/ielts-vocabulary-dictionary/main/dictionary/`, and `version.json` `build` must equal the `BUILD` in the file.
- `dictionary/scripts/`: the dictionary's build scripts.
- `grammar/index.html` + `grammar/version.json`: IELTS English Grammar Book (offline copy, spelling dictionary embedded), SRC `.../main/grammar/`.
- Root `index.html` and `version.json` are a small bridge for dictionary copies downloaded before the move. Do not overwrite them with the full book; put book updates in the book's folder.
