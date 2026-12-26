# Samsung Galaxy Tab Active Pro Wi-Fi · SM-T540 · Linux 4.9.337 backport

Android BOOT kernel source for [LineageOS 24.0, Android 17](https://github.com/mpexx/lineageos-24-unofficial-sm-t540-4.9-backport/releases/tag/lineage-24.0-20261226). Device codename `gtactivexlwifi`, board r03. The BOOT kernel embeds the first-stage ramdisk and six firmware files. This tree is for the kernel only.

## Sources

- [Galaxy Tab S5e Linux 4.9 backport by anton-scholten and contributors](https://github.com/anton-scholten/android_kernel_samsung_sdm670/tree/4d88c14d44e2fce7fb1659721ef346f6344e453a) with [Samsung board sources from klarnet2009](https://github.com/klarnet2009/android_kernel_samsung_gtactivexl/tree/a84d69af90ae9f955ddd3c33e9eec5c9ae886ba2).
- Includes the HX8279 panel, ISL98608 power control, STM touch driver, board and SPI configuration, audio and WLAN compile fixes. See [COPYING](COPYING) and the original source headers.
- [Device tree, recovery packaging and device-specific build scripts](https://github.com/mpexx/lineageos-24-unofficial-sm-t540-4.9-backport/tree/lineage-24.0-20261226/backport).
- [Lineage Recovery kernel source](https://github.com/mpexx/android_kernel_samsung_gtactivexlwifi/tree/recovery-20261226). The recovery uses an external ramdisk.
- The BOOT tree also includes the display handoff, WLAN, GPIO expander, Goodix fingerprint, CS35L41 audio and SM5705 camera flash changes. All patches are applied in this snapshot. Do not apply the device patches again.

## Build

On Linux, use the Android LLVM prebuilt clang-r584948b, GNU cross tools with prefixes `aarch64-linux-gnu-` and `arm-linux-gnueabi-`, make, bc, bison, flex, Perl, Python 3.11 or later, OpenSSL 3 with development headers, libelf and pahole. Put the toolchains on PATH. Use a short checkout path such as `~/k/src` to avoid the shell argument length limit when compiling Qualcomm WLAN. Use a separate output directory for each variant.

Download the [signed device ZIP](https://github.com/mpexx/lineageos-24-unofficial-sm-t540-4.9-backport/releases/download/lineage-24.0-20261226/lineage-24.0-20261226-UNOFFICIAL-gtactivexlwifi.zip) to the parent directory. The extractor reads the original compressed initramfs and six GPU firmware inputs from BOOT after checking the release and kernel digests. It writes them to the output directory and to `../los-system49/system13/gpu-fw` respectively, as required by the original kernel configuration. The proprietary firmware is not part of this source tree.

```sh
python3 sm-t540/extract.py ../lineage-24.0-20261226-UNOFFICIAL-gtactivexlwifi.zip ../out-boot
bash sm-t540/build.sh ../out-boot
```

The script generates the board configuration and compares it against the configuration extracted from the release kernel. Set `CONFIG_ONLY=1` to stop there. The kernel output is `arch/arm64/boot/Image.gz` inside the build directory. This is not a flashable Android image. The source revision string, timestamp and generated signing keys can differ between builds. No private signing keys are included.

## Device tree and packaging

The device uses the original CWJ1 board DTB appended after Image.gz. For Android BOOT the device packaging script sets `/firmware/android/boot_devices` to `soc/7c4000.sdhci` with fdtput. Recovery uses the unmodified board DTB. See [pack-recovery.py](https://github.com/mpexx/lineageos-24-unofficial-sm-t540-4.9-backport/blob/lineage-24.0-20261226/backport/pack-recovery.py) for the boot format and checks. The original source ROM and the external recovery ramdisk are separate from the kernel build.

This is an experimental device port based on a retired kernel series. Android's security patch date does not imply full kernel security coverage.
