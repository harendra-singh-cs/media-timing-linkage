#!/usr/bin/env bash
# Usage: bash run_all.sh   (needs git, Python 3.12 or later, and the packages in requirements.txt)
set -euo pipefail
cd "$(dirname "$0")"
get() {  # address, commit, folder
  if [ ! -d "data/$3/.git" ]; then
    mkdir -p "data/$3"
    git -C "data/$3" init -q
    git -C "data/$3" remote add origin "$1"
  fi
  GIT_LFS_SKIP_SMUDGE=1 git -C "data/$3" fetch -q --depth 1 origin "$2"
  GIT_LFS_SKIP_SMUDGE=1 git -C "data/$3" checkout -q "$2"
}
get https://github.com/BUTSpeechFIT/AMI-diarization-setup 2509d8933721023fab4def2618aabd5c28eb82e9 ami
get https://github.com/FrenchKrab/IS2023-powerset-diarization 6e87578f24891d5b61e0dcd0e5ab4a085a65e251 powerset
mkdir -p results figures
python3 src/study1_simulated_source.py data/ami results
python3 src/study2_second_recording.py data/ami data/powerset results
python3 src/study3_sparse_speakers.py data/ami results
python3 src/make_results_md.py results RESULTS.md
python3 src/make_figures.py results figures
python3 src/check_article_numbers.py results
