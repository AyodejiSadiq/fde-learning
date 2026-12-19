# Progress log
## Week 1 - terminal basics
- pwd: print working directory, it shows you your current directory 
- cd job search failed because job search is not considered a single word because of the white space: fixed by using 'job search'
-mkdir -p: to create a project directory 
## Nov 9 - Python day 1
- Pset 0: Indoor Voice + Playback Speed done (in pset0/pset0.py). Making Faces, Einstein, Tip Calculator left
- input() always gives text; wrap it in int() to get a number. Variables made inside a function only exist inside it (scope)
- && = next only if success, || = next only if fail, ; = always
2026-12-07: Missing Semester L2 done, quiz 6/6
2026-12-08: Mission 1 - backed up pset1/pset2 with dated cp; %Y = 2026, %y = 26; mv renames
2026-12-08: Mission 2 - run.sh: if "$@"; then PASS else FAIL. PASS = didn't crash, not = correct. chmod +x makes a script runnable
2026-12-09: SQLBolt done (1-18). Quiz 3/3: GROUP BY + COUNT, HAVING filters groups (WHERE filters rows), UPDATE always with WHERE
2026-12-10: Algorithms #1 has_duplicates - seen list grows in loop, return True inside loop, return False AFTER loop, .strip() each name. Set = faster lookups. Felt hard; redo from memory next session
2026-12-10: Redo of has_duplicates from memory - done. split turns one string into a list (without it the loop goes letter by letter). No return = None, not False
2026-12-13: Missing Semester L5 git done. Quiz 4/5: commit = snapshot + message + link to previous (missed). add -> commit; status/log/diff; commit is local, push sends to origin (GitHub)
2026-12-13: git init at job search  coding/, .gitignore (private folders, *_2026-*.py backups, *.swp), 2 commits. git rm --cached = untrack but keep file. | runs commands AT THE SAME TIME (caused index.lock), use && for 'then'. Next: gh auth login, push, sed cleanup with git diff
2026-12-14: GitHub live: github.com/AyodejiSadiq/fde-learning (gh auth login, brew link gh, remote add origin, push -u). sed cleanup: preview with plain sed, apply with -i '', grep first ('Yes' trap -> precise pattern 'Y '), grep -E "X|Y|Z", check with git diff. 5 commits
2026-12-19: worked on the missing semester scriptd like awk, sort, uniq...i also completed some of the functions for the job tracker
