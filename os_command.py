import subprocess
#Utilizei isto para rodar o código do aluno!
# Run a command string and capture its text output
result = subprocess.run(
    f"python3 args.py {1} {2} {3}",          # Use "dir" on Windows
    shell=True,        # Required when passing a single command string
    capture_output=True,
    text=True          # Returns output as a string instead of bytes
)

print("Output:", result.stdout)
print("Errors:", result.stderr)
print("Exit Code:", result.returncode)
