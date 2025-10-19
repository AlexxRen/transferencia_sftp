import paramiko
from pathlib import Path

def upload_file(local_path, remote_path, sftp_config):
    transport = paramiko.Transport((sftp_config["host"], sftp_config["port"]))
    transport.connect(username=sftp_config["user"], password=sftp_config["password"])
    sftp = paramiko.SFTPClient.from_transport(transport)
    sftp.put(local_path, remote_path)
    sftp.close()
    transport.close()

if __name__ == "__main__":
    sftp_config = {
        "host": "192.168.1.10",
        "port": 22,
        "user": "seguroglobal",
        "password": "claveSegura!"
    }
    upload_file("data/reclamos_20251019.csv", "/inbox/reclamos_20251019.csv", sftp_config)
