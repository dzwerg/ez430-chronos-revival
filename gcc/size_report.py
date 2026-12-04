"""Report allocated CC430F6137 memory by address, including .noinit/.heap."""
import re
import subprocess
import sys

elf = sys.argv[1]
output = subprocess.check_output(["msp430-elf-objdump", "-h", elf], text=True)
flash = ram = 0
lines = output.splitlines()
for index, line in enumerate(lines):
    match = re.match(r"\s*\d+\s+\S+\s+([0-9a-f]+)\s+([0-9a-f]+)\s+([0-9a-f]+)", line)
    if not match:
        continue
    size, vma, lma = (int(value, 16) for value in match.groups())
    flags = lines[index + 1]
    if "ALLOC" in flags and 0x1C00 <= vma < 0x2BFE:
        ram += size
    if "LOAD" in flags and 0x8000 <= lma < 0x10000:
        flash += size
if not flash or flash > 32768 or ram > 4094:
    raise SystemExit("Unexpected CC430F6137 memory usage")
print(f"Flash (loadable sections): {flash} / 32768 bytes ({flash / 32768:.1%})")
print(f"Static RAM (including .noinit and reserved .heap): {ram} / 4094 bytes ({ram / 4094:.1%})")
print("Runtime stack and additional heap usage are not included.")
