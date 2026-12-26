#!/usr/bin/env bash
# Build the kernel only. No signing material from the original build is needed.
set -euo pipefail
cd "$(dirname "$0")/.."
out=$(realpath -m "${1:?pass an out-of-tree build directory}")
mkdir -p "$out"
export ARCH=arm64 CROSS_COMPILE_ARM32=arm-linux-gnueabi- CROSS_COMPILE=aarch64-linux-gnu- CLANG_TRIPLE=aarch64-linux-gnu-
export KBUILD_BUILD_USER=builder KBUILD_BUILD_HOST=t540
unset SEC_BUILD_CONF_USE_FINGERPRINT_TZ
if grep -qx 'CONFIG_SENSORS_GW32X=y' sm-t540/kernel.config;then
    export SEC_BUILD_CONF_USE_FINGERPRINT_TZ=true
fi
args=(HOSTLOADLIBES_sign-file=-l:libcrypto.so.3 HOSTLOADLIBES_extract-cert=-l:libcrypto.so.3 O="$out" LLVM=1 LLVM_IAS=1 CC=clang HOSTCFLAGS=-fcommon)
make "${args[@]}" gtactivexlwifi_defconfig
cmp sm-t540/kernel.config "$out/.config"
if [[ ${CONFIG_ONLY:-0} == 1 ]]; then exit 0;fi
if [[ -f sm-t540/inputs.sha256 ]];then
    (cd "$out";sha256sum -c "$OLDPWD/sm-t540/inputs.sha256")
fi
make "${args[@]}" -j"${JOBS:-8}" Image.gz
