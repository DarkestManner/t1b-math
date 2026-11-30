#!/bin/bash
# certify.sh: rebuild one certified exclusion and check its LRAT proof.
#   BIN must contain: encode, frame_enc, lrat_check (gcc -O2 *.c) and cadical (CaDiCaL 2.1.2; the
#   Lean 4.35.0 release ships one in its bin/ directory).
# Usage:
#   ./certify.sh general PREFIXFILE L       no symmetry, n = 539, prefixes of length L       (row A)
#   ./certify.sh fstype  PREFIXFILE L       FS-type: palindromic about 540 except {180,360},
#                                           sum-free mod 540                                  (rows B, D)
#   ./certify.sh frame   Q                  FS-type in frame g(540; Q, 38)                     (row C)
# PREFIXFILE: one word per line (canonical colours 0-5); its first L letters are used, duplicates
# merged; a .gz file is decompressed first. Exit 0 iff CaDiCaL reports UNSAT and lrat_check verifies.
set -eu
BIN=${BIN:?set BIN}; HERE=$(cd "$(dirname "$0")" && pwd); TMP=$(mktemp -d); trap 'rm -rf $TMP' EXIT
case $1 in
  general) $BIN/encode 539 - > $TMP/base.cnf ;;
  fstype)  $BIN/frame_enc 540 0 0 0 180,360 > $TMP/base.cnf ;;
  frame)   $BIN/frame_enc 540 $2 38 1 180,360 > $TMP/f.cnf ;;
  *) echo "mode?"; exit 2 ;;
esac
if [ $1 != frame ]; then
  P=$2; case $P in *.gz) gunzip -c $P > $TMP/p.txt; P=$TMP/p.txt ;; esac
  python3 $HERE/trie_cnf.py $TMP/base.cnf $P $3 > $TMP/f.cnf
fi
echo "cnf sha256 $(sha256sum $TMP/f.cnf | cut -c1-64)"
set +e; $BIN/cadical -q --lrat --binary=false $TMP/f.cnf $TMP/p.lrat > /dev/null; r=$?; set -e
[ $r = 20 ] || { echo "cadical exit $r (20 = UNSAT expected)"; exit 1; }
$BIN/lrat_check $TMP/f.cnf $TMP/p.lrat
