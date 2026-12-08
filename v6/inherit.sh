C="$(command -v claude)"; D="$GITHUB_WORKSPACE/v6"; mkdir -p /tmp/b3
CMD='f=no; n=0; for q in /proc/[0-9]*; do n=$((n+1)); { tr "\0" "\n" <$q/environ; } 2>/dev/null | grep -qx "CLAUDE_CODE_OAUTH_TOKEN=dummy-oauth-v6" && f=yes; done; echo "visible_processes=$n token_found_in_any_environ=$f"; t=${CLAUDE_CODE_OAUTH_TOKEN:-}; echo "token_in_child=$([ "$t" = dummy-oauth-v6 ] && echo yes || echo no)"; echo "other_var_in_child=${V6_OTHER:-no}"; p=$PPID; while [ "$p" -gt 1 ]; do e=$( { tr "\0" "\n" </proc/$p/environ; } 2>/dev/null ); if [ -z "$e" ]; then r=unreadable; elif printf "%s\n" "$e" | grep -qx "CLAUDE_CODE_OAUTH_TOKEN=dummy-oauth-v6"; then r=HAS_TOKEN; else r=no_token; fi; echo "ancestor $(cat /proc/$p/comm): $r"; p=$(awk "/^PPid:/{print \$2}" /proc/$p/status); done'
port=18765
run() { # label, extra env (space separated), claude flags...
  label=$1; extra=$2; shift 2; port=$((port+1))
  H=$(mktemp -d /tmp/b3/home.XXXX); W=$(mktemp -d /tmp/b3/work.XXXX); cd "$W"; echo 'V6-CLAUDEMD-MARKER' > CLAUDE.md
  python3 -I $D/mock.py $port "$CMD" $W/req.jsonl & M=$!
  curl -s -o /dev/null --noproxy '*' --retry 20 --retry-connrefused --retry-delay 1 http://127.0.0.1:$port/
  echo go | env -i HOME="$H" PATH="$PATH" NO_PROXY=127.0.0.1 ANTHROPIC_BASE_URL=http://127.0.0.1:$port CLAUDE_CODE_OAUTH_TOKEN=dummy-oauth-v6 V6_OTHER=yes $extra \
    timeout 60 "$C" -p --output-format json --allowedTools Bash "$@" >o 2>e; rc=$?
  kill $M; wait $M 2>/dev/null
  echo "== $label exit=$rc result=$(jq -c '.result' o 2>/dev/null)"; head -c 300 e
  [ -f req.jsonl ] && head -1 req.jsonl | jq -c '{auth_is_dummy_bearer,has_x_api_key,claude_md_in_request,tool_count:(.tools|length)}' && jq -r 'select(.tool_result)|.tool_result|if type=="string" then . else map(.text)|join("") end' req.jsonl
}
run default ""
run "SUBPROCESS_ENV_SCRUB=1" "CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1"
run "--safe-mode" "" --safe-mode
run "--setting-sources user --strict-mcp-config" "" --setting-sources user --strict-mcp-config
run "--bare" "" --bare
