# mb.sh A B … : Bot-Stände einzeln zusammenführen; bei Konflikt sofort abbrechen (nichts mit Konfliktmarken sichern)
S=C:/Users/robo7/AppData/Local/Temp/claude/s/280417928614/scratchpad; [ -n "$(git status --short)" ] && { echo "erst sichern"; exit 1; }
for w in "$@"; do n=$(git log --oneline HEAD..refs/heads/wahrzeichen-$w --no-merges | wc -l); [ $n = 0 ] && continue; if git merge --no-edit refs/heads/wahrzeichen-$w >/dev/null 2>&1; then echo "$w: $n neu, ok"; else git diff --name-only --diff-filter=U | sed "s/^/$w Konflikt: /"; git merge --abort; fi; done; bash $S/pruef.sh $S/chk.mjs
