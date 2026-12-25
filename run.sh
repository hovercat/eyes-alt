#!/bin/sh
# Same content, smooth and heavy, read by the reader before and after the change. Then the old damage test.
cd "$(dirname "$0")" || exit 1
new=~/uliuli/skills/human-reader/reader.py
for text in texts/*.md ../cognition/texts/*.md; do for seed in ${SEEDS:-1 2 3}; do
  echo "before before/reader.py $text $seed"
  echo "eyes $new $text $seed --without look flow"
  echo "flow $new $text $seed --without look"
done; done | xargs -P 8 -L 1 sh -c '
  config=$0 reader=$1 text=$2 seed=$3; shift 3
  [ "$config" = before ] && set -- --without look
  out=runs/$(basename "$text" .md)--$config--s$seed
  [ -s "$out.json" ] || "$reader" "$text" --seed "$seed" --no-voice --readers power-user skimmer non-native "$@" --json "$out.json" > "$out.txt" 2>&1 || echo "FAILED $out"'
