#!/bin/bash
# Поиск работ олимпиады на Mac: все аккаунты (/Users/*) + их Корзины.
# Ищет папки, где лежит A.py или 0_pamyatka.png / *_zadacha.png, по любому имени папки.
# Ничего не удаляет, только копирует на флешку.
# Запуск: sudo bash find_olymp_mac.sh   (Терминалу нужен «Полный доступ к диску»)
HERE="$(cd "$(dirname "$0")" && pwd)"
PC="$(scutil --get ComputerName 2>/dev/null || hostname)"
OUT="$HERE/found/$PC"; mkdir -p "$OUT"
CSV="$OUT/отчёт.csv"; printf '\xEF\xBB\xBFСтатус;Аккаунт;Папка;Изменено;Первые строки;Скопировано в\n' > "$CSV"
TEMPLATE='# Фамилия Имя, класс:'
n=0; total=0
echo "Ищу в /Users (несколько минут)..."
while IFS= read -r dir; do
  case "$dir" in *site-packages*|*node_modules*|"$HERE"*) continue;; esac
  total=$((total+1))
  owner=$(echo "$dir" | sed -E 's|.*/Users/([^/]+).*|\1|'); [[ "$dir" == */.Trash/* ]] && owner="$owner (корзина)"
  heads=""; work=0
  for f in "$dir"/*.py; do
    [ -f "$f" ] || continue
    first=$(grep -m1 -v '^[[:space:]]*$' "$f" | tr -d '\r;' | sed 's/[[:space:]]*$//')
    cnt=$(grep -cv '^[[:space:]]*$' "$f")
    heads="$heads$(basename "$f"): $first | "
    if [ "$cnt" -gt 1 ] || { [ "$cnt" -eq 1 ] && [ "$first" != "$TEMPLATE" ]; }; then work=1; fi
  done
  last=$(stat -f '%Sm' -t '%d.%m.%Y %H:%M' "$dir")
  dest=""
  if [ $work -eq 1 ]; then
    n=$((n+1)); dest="$OUT/$(printf %02d $n)_${owner// /_}_$(basename "$dir")"
    cp -R "$dir" "$dest"; status="ЕСТЬ РАБОТА"; echo " + $owner | $heads"
  else status="пустой шаблон"; fi
  echo "$status;$owner;$dir;$last;$heads;$dest" >> "$CSV"
done < <(find "${ROOT:-/Users}" -xdev \( -name A.py -o -name 0_pamyatka.png -o -name '*_zadacha.png' \) -type f 2>/dev/null | xargs -I{} dirname "{}" | sort -u)
echo; echo "Компьютер: $PC. Найдено папок: $total, с работой: $n."; echo "Отчёт и копии: $OUT"
