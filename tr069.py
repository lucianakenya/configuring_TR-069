import paramiko
import getpass
import socket

def is_host_reachable(host_ip):
    try:
        # Check if the host IP is reachable
        socket.create_connection((host_ip, 22), timeout=2)
        return True
    except (socket.timeout, ConnectionRefusedError):
        return False

def execute_command(ssh, command):
    stdin, stdout, stderr = ssh.exec_command(command)
    stdin.flush()
    return stdout.read().decode('utf-8')

# Prompt the user for the host IP, username, and password
host_ip = input("Enter target host IP: ")
username = 'admin'
password = getpass.getpass("Enter target host password: ")

# Check if the host is reachable
if not is_host_reachable(host_ip):
    print("Error: Host is not reachable.")
    exit()

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# Define the command sequence
commands = ['tr069-client set acs-url="http://acs.liquidtelecom.net:9675/ke/CPEManager/CPEs/Auth_Basic/genericTR69" enabled=yes password=7rc4dWyXwBNRfXThzCpd9ket periodic-inform-interval=1h username=KEtr069User']

try:
    ssh.connect(host_ip, username=username, password=password)

    for command in commands:
        output = execute_command(ssh, command)
        print(f"Command: {command}\nOutput: {output}\n")

except paramiko.AuthenticationException:
    print("Authentication failed, please verify your credentials")
except paramiko.SSHException as e:
    print(f"Unable to establish SSH connection: {e}")
except paramiko.BadHostKeyException as e:
    print(f"Unable to verify server's host key: {e}")
finally:
    ssh.close()