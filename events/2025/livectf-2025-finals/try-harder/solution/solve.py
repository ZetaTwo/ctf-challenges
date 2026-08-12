import asyncio
import subprocess
import tempfile

async def run(i):
    if False:
        with tempfile.TemporaryDirectory() as d:
            p = await asyncio.create_subprocess_exec("valgrind", "--tool=callgrind", "/challenge-try-harder", stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=d)
            stdout, stderr = await p.communicate(i.encode())

            x = int(stderr[stderr.find(b"Collected : "):].split(b"\n")[0].split(b" : ")[1])

            return x
    if True:
        p = await asyncio.create_subprocess_exec("qemu-x86_64", "-d", "exec", "/challenge-try-harder", stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout, stderr = await p.communicate(i.encode())

        #print(stdout.decode())
        return stderr.count(b"Trace ")


async def main():
    tasks = []

    for n in range(1,40):
        i = "A"*n
        tasks.append((i, run(i)))

    results = await asyncio.gather(*(task[1] for task in tasks))

    last = "", 0

    for i, result in zip((task[0] for task in tasks), results):
        print(f"{i} {result}")

        if last[1] == result:
            break
        last = i, result


    template = last[0]

    for which in range(30, -1, -1):
        tasks = []
        for ch in '-_{}ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789':
            i = template[:which] + ch + template[(which + 1):]

            tasks.append((i, run(i)))

        results = await asyncio.gather(*(task[1] for task in tasks))

        best = template, 0

        for i, result in zip((task[0] for task in tasks), results):
            print(f"{i} {result}")
            if result > best[1]:
                best = i, result

        print(f"best: {best}")
        template = best[0]


asyncio.run(main())