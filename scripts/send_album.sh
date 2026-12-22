#!/usr/bin/env bash
# Sends the next unsent post (folder under posts/) to the Telegram channel as a swipeable album.
set -euo pipefail

: "${TELEGRAM_BOT_TOKEN:?Secret TELEGRAM_BOT_TOKEN is not set}"
chat="${TELEGRAM_CHAT_ID:-@corectai}"

touch posted.txt

# Scheduled runs can be delayed by hours. Never post at night (Tehran time).
if [ "${EVENT:-}" = "schedule" ]; then
  hour="$(TZ=Asia/Tehran date +%H | sed 's/^0//')"
  if [ "${hour:-0}" -lt 9 ] || [ "${hour:-0}" -ge 23 ]; then
    echo "Night in Tehran (hour $hour), skipped."; exit 0
  fi
fi

# One-off schedules (a fixed day of the month) only count in 2026, so they cannot fire again next year.
case "${SCHEDULE:-}" in
  "30 7 * * *"|"30 14 * * *"|"") ;;
  *) if [ "$(date -u +%Y)" != "2026" ]; then echo "Old one-off schedule, skipped."; exit 0; fi ;;
esac

post="${POST_INPUT:-}"
if [ -z "$post" ] && [ "${EVENT:-}" = "push" ] && [ -f send-now.txt ]; then
  post="$(awk 'NR==1{print $1}' send-now.txt)"
fi

if [ -z "$post" ]; then
  for d in $(ls -1 posts | sort); do
    if ! grep -qx "$d" posted.txt; then
      post="$d"
      break
    fi
  done
fi

if [ -z "$post" ]; then
  echo "No unsent posts left."
  exit 0
fi

dir="posts/$post"
if [ ! -f "$dir/1.jpg" ] || [ ! -f "$dir/2.jpg" ] || [ ! -f "$dir/caption.txt" ]; then
  echo "Missing files in $dir (need 1.jpg, 2.jpg, caption.txt)"
  exit 1
fi

n=$(ls "$dir"/*.jpg | wc -l)
media="[]"; args=()
for i in $(seq 1 "$n"); do
  if [ "$i" -eq 1 ]; then
    media=$(echo "$media" | jq -c --rawfile cap "$dir/caption.txt" --arg m "attach://p$i" '. + [{type:"photo",media:$m,caption:($cap|rtrimstr("\n"))}]')
  else
    media=$(echo "$media" | jq -c --arg m "attach://p$i" '. + [{type:"photo",media:$m}]')
  fi
  args+=(-F "p$i=@${dir}/$i.jpg")
done

resp=$(curl -sS --max-time 180 -X POST \
  "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMediaGroup" \
  --form-string "chat_id=${chat}" \
  --form-string "media=${media}" \
  "${args[@]}")

ok=$(echo "$resp" | jq -r '.ok')
if [ "$ok" != "true" ]; then
  echo "Telegram error: $(echo "$resp" | jq -r '.description')"
  exit 1
fi

echo "Sent post $post, message ids: $(echo "$resp" | jq -c '[.result[].message_id]')"
grep -qx "$post" posted.txt || echo "$post" >> posted.txt
