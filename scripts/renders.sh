#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "zuidwest 215,38 -.1 1600x1050" "vlotbrug 200,40 -.1 1500x1150" "waterpoort 200,40 -.1 1400x1100" "zuid 200,38 -.1 1500x1050" "oostbrug 120,35 -.1 1500x1050" "hoofdpoort 110,35 -.1 1400x1150" "binnenplein 300,40 0 1600x1050" "paviljoen 300,40 0 1500x1050" "poort_binnen 230,40 -.05 1500x1100" "geschut 200,38 .25 1500x1050" "noordoost 60,35 -.1 1500x1000" "lucht 200,40 -.1 1700x1200" "lucht_west 215,42 -.1 1600x1150" "boven 215,45 -.1 1500x1300" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
