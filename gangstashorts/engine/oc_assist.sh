#!/usr/bin/env bash
# Ask an OpenCode Zen free model for channel help. Usage: oc_assist.sh <name> "<task>" [model]
# Output is a DRAFT only: Claude reviews it against MASTER_RULES.md before use.
set -e
export PATH=$HOME/.opencode/bin:$PATH
name=$1; task=$2; model=${3:-opencode/nemotron-3.5-super-vl-free}
here=$(cd "$(dirname "$0")" && pwd); out=$here/../oc_out/$name.txt
tmp=$(mktemp -d); cd "$tmp"     # empty dir: the model sees no project files
{ cat "$here/oc_brief.md"; echo; echo "TASK: $task"; } > prompt.txt
opencode run -m "$model" "$(cat prompt.txt)" 2>&1 | sed -e 's/\x1b\[[0-9;]*m//g' | grep -v '^> build' > "$out"
rm -rf "$tmp"; echo "$out"
