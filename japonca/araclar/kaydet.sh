#!/bin/bash
# Çeviri sürerken ilerlemeyi düzenli olarak dala kaydeder (kapsayıcı kaybolursa iş kaybolmasın)
cd "$(dirname "$0")/../.."
for i in $(seq 1 ${1:-11}); do
  sleep ${2:-600}
  git add japonca/calisma/ceviri japonca/calisma/duzeltme japonca/calisma/parcalar japonca/terimler.tsv
  if ! git diff --cached --quiet; then
    n=$(ls japonca/calisma/ceviri | wc -l)
    git commit -qm "Çeviri ilerlemesi: $n parça

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01GwUAWMPKKGznaFPkRBktHC"
    git push -q origin claude/serene-mccarthy-vkjnnk || echo "push hatası $(date)"
  fi
done
