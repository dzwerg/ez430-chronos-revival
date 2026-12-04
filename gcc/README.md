# Building the Chronos firmware

Target: TI CC430F6137. Default build directory: `gcc/build/868`.
Source selection and compiler/linker optimization flags are unchanged.
The existing firmware has no radio stack: FREQUENCY selects a compatible output
directory (433, 868 or 915), and does not enable radio functionality.

## Linux

Install TI MSP430-GCC **9.3.1.11** and device support **1.212**.
Exact TI URLs and SHA-256 checksums are recorded in `.github/workflows/firmware.yml`.
Add the compiler's `bin` to PATH, then run:

```sh
make -C gcc -j2 FREQUENCY=868 SUPPORT_DIR=/path/to/msp430-gcc-support-files/include
```

## Windows (PowerShell with native Windows GNU Make and TI compiler on PATH)

```powershell
cd gcc
$env:MSYS2_ARG_CONV_EXCL = '*'
make 'SHELL=cmd.exe' '.SHELLFLAGS=/d /c' FREQUENCY=868 SUPPORT_DIR=C:/ti/msp430-gcc/include
```

For MSYS2 GNU Make, use its default sh shell instead of `SHELL=cmd.exe`:

```powershell
cd gcc
make FREQUENCY=868 SUPPORT_DIR=C:/ti/msp430-gcc/include
```

MSYS2 Make and native cmd.exe differ in argument quoting; do not mix them.
`MSP430_GCC_INCLUDE_DIR`
can supply the support path instead of `SUPPORT_DIR`. `make clean` removes
all frequency build directories. Clean before changing toolchains or flags.
Header dependency files support incremental source/header edits.

## GitHub Actions

Every push and pull request builds on Ubuntu 24.04. Once this workflow is on
the default branch, Actions → Firmware → Run workflow also starts a build.
Download the artifact from the completed run: HEX, BIN, ELF, MAP, SHA256SUMS
and size-report.txt. The summary includes Flash and static RAM use; stack and
heap usage require runtime assessment. CI verifies HEX and BIN agree.

Pushing a version tag such as `v2.3.1` builds that exact commit and publishes
the files to its GitHub Release only after a successful build. Other tags
build without publishing. Re-running a version tag replaces its release assets.
No tag or release is needed for routine development builds.
