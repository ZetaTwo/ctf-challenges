import asyncio
import subprocess

import string


addrs = [
#0xa05,
0xab8,
0xb61,
0xc0a,
0xcb0,
0xd56,
0xdfc,
0xea5,
0xf4b,
0xff1,
0x109a,
0x1140,
0x11e9,
0x128f,
0x1335,
0x13de,
0x1487,
0x1536,
0x15e2,
0x168e,
0x173d,
0x17ec,
0x189b,
0x1945,
0x19f4,
0x1aa0,
0x1b4f,
0x1bfe,
0x1cad,
0x1d59,
0x1e05,
0x1eb4
]


offs = [
2,
0xd,
3,
6,
0x14,
7,
0x19,
0x16,
0x1e,
4,
0xa,
9,
0xc,
8,
0x11,
0xb,
0x17,
0x1a,
0,
0xe,
0x12,
0xf,
1,
0x15,
0x18,
0x1d,
0x1b,
0x1c,
0x10,
5,
0x13
]


async def run(x, i):
    p = await asyncio.create_subprocess_exec('/usr/lib/wine/wine', x, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    try:
        stdout, stderr = await asyncio.wait_for(p.communicate(f"{i}\n".encode()), timeout=4)
        return False, stdout
    except TimeoutError:
        p.kill()
        return True, b""


b = '/challenge-obf.exe'

with open(b, 'rb') as f:
    conts = f.read()


async def main():
    tmpl = 'AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA'
    for (off, addr) in list(zip(offs, addrs)):
        conts2 = conts[:]
        conts2 = conts2[:addr] + b'\xeb\xfe' + conts2[addr+2:]

        with open(f'/tmp/chal-{addr:x}.exe', 'wb') as f:
            f.write(conts2)

        got_one = False
        # for off in range(31):
        if True:
            tasks = []
            x = f'/tmp/chal-{addr:x}.exe'

            for ch in string.printable[:-5]:
                # p = subprocess.Popen(['/usr/lib/wine/wine', f'/tmp/chal-{addr:x}.exe'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

                i = tmpl[:off] + ch + tmpl[(off+1):]

                tasks.append((i, run(x, i)))

            results = await asyncio.gather(*(task[1] for task in tasks))

            for i, result in zip((task[0] for task in tasks), results):
                print(f"{x} {i} {result}")

                if result[0]:
                    tmpl = i
                    got_one = True

            if not got_one:
                print("oh no")
                input()

            #input()

    print(tmpl)

asyncio.run(main())
