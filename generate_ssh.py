import subprocess
import os

ssh_dir = os.path.expanduser('~/.ssh')
if not os.path.exists(ssh_dir):
    os.makedirs(ssh_dir)

private_key_path = os.path.join(ssh_dir, 'id_ed25519')

result = subprocess.run(
    ['ssh-keygen', '-t', 'ed25519', '-C', 'mzc5210603-ops@github', '-f', private_key_path, '-N', ''],
    input='\n',
    capture_output=True,
    text=True
)

print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("Return code:", result.returncode)

public_key_path = private_key_path + '.pub'
if os.path.exists(public_key_path):
    with open(public_key_path, 'r') as f:
        print(f"\n公钥内容:\n{f.read()}")