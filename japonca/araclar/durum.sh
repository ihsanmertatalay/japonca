#!/bin/bash
# terim toplar, biten parçaları doğrular, sayıları yazar
cd "$(dirname "$0")"
W=/root/.claude/projects/-home-user-japonca/dd981a5f-6399-5b73-86bc-8c55cef2c546/subagents/workflows
python3 terim_topla.py $W/*/journal.jsonl; wc -l < ../terimler.tsv
for k in "$@"; do ls ../calisma/ceviri/${k}_*.txt | xargs -n1 basename -s .txt; done | xargs -P4 -I{} sh -c 'python3 dogrula.py {} | grep HATA | sed "s/^/{} /"' | head -20
ls ../calisma/ceviri | cut -d_ -f1 | sort | uniq -c | tr '\n' ' '
