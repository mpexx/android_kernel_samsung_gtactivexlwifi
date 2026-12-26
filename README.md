# Samsung Galaxy Tab Active Pro Wi-Fi · SM-T540 · Linux 4.9.337 backport

Recovery kernel source for [LineageOS 24.0, Android 17](https://github.com/mpexx/lineageos-24-unofficial-sm-t540-4.9-backport/releases/tag/lineage-24.0-20261226). Device codename `gtactivexlwifi`, board r03. The recovery uses an external ramdisk. This tree is for the kernel only.

## Sources

- [Galaxy Tab S5e Linux 4.9 backport by anton-scholten and contributors](https://github.com/anton-scholten/android_kernel_samsung_sdm670/tree/4d88c14d44e2fce7fb1659721ef346f6344e453a) with Samsung T540 driver sources from revision `a84d69af90ae9f955ddd3c33e9eec5c9ae886ba2`.
- Includes the HX8279 panel, ISL98608 power control, STM touch driver, board and SPI configuration, audio and WLAN compile fixes. See [COPYING](COPYING) and the original source headers.
- [Device tree, recovery packaging and device-specific build scripts](https://github.com/mpexx/lineageos-24-unofficial-sm-t540-4.9-backport/tree/lineage-24.0-20261226/backport).
- [Android BOOT kernel source](https://github.com/mpexx/android_kernel_samsung_gtactivexlwifi/tree/lineage-24.0-20261226).

## Build

On Linux, use the Android LLVM prebuilt clang-r584948b, GNU cross tools with prefixes `aarch64-linux-gnu-` and `arm-linux-gnueabi-`, make, bc, bison, flex, Perl, Python 3, OpenSSL 3 with development headers, libelf and pahole. Put the toolchains on PATH. Use a separate output directory for each variant.

```sh
bash sm-t540/build.sh ../out-recovery
```

The script generates the board configuration and compares it against the configuration extracted from the release kernel. Set `CONFIG_ONLY=1` to stop there. The kernel output is `arch/arm64/boot/Image.gz` inside the build directory. This is not a flashable Android image. The source revision string, timestamp and generated signing keys can differ between builds. No private signing keys are included.
