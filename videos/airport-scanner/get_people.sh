#!/bin/bash
# people: Microsoft Rocketbox avatars (MIT licence), only the ones used here, then converted into assets_ph/people
set -e; HERE="$(cd "$(dirname "$0")"; pwd)"; D=/home/user/microsoft; mkdir -p $D; cd $D
[ -d microsoft-rocketbox ] || git clone -q --filter=blob:none --no-checkout --depth 1 https://github.com/microsoft/Microsoft-Rocketbox microsoft-rocketbox
cd microsoft-rocketbox; git config core.sparseCheckout true
{ echo '/LICENSE*'; for p in Professions/Security_Male_01 Professions/Security_Female_01 Professions/Business_Male_02 Professions/Business_Male_04 Professions/Business_Male_06 Professions/Business_Female_02 Professions/Medical_Male_03 Adults/Male_Adult_02 Adults/Male_Adult_03 Adults/Male_Adult_07 Adults/Male_Adult_08 Adults/Male_Adult_12 Adults/Male_Adult_13 Adults/Male_Adult_14 Adults/Male_Adult_20 Adults/Female_Adult_01 Adults/Female_Adult_04 Adults/Female_Adult_05 Adults/Female_Adult_07 Adults/Female_Adult_08 Adults/Female_Adult_09; do echo "/Assets/Avatars/$p/Export/$(basename $p).fbx"; echo "/Assets/Avatars/$p/Textures/"; done; } > .git/info/sparse-checkout
git checkout -q HEAD; cd "$HERE"; python3.11 prep_people.py all
