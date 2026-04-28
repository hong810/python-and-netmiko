import paramiko
import time
import os
from getpass import getpass

user = input('Username:')

pw = getpass('password:')

# 获取脚本所在目录，构建ip.txt的绝对路径
script_dir = os.path.dirname(os.path.abspath(__file__))
ip_file_path = os.path.join(script_dir, "ip.txt")

f = open(ip_file_path, "r")

for line in f.readlines():

      ip = line.strip()

      ssh = paramiko.SSHClient()

      ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

      ssh.connect(hostname=ip,username=user,password=pw)

      print("恭喜您成功登录ensp的路由器！", ip)

      command =  ssh.invoke_shell()

      command.send("system\n")

      command.send("stelnet server enable\n")

      command.send("ssh server timeout 120\n")

      command.send("vlan 20\n")

      command.send("quit\n")

      command.send("ospf\n")

      command.send("area 0\n")

      command.send("net 192.168.59.0 0.0.0.255\n")

      command.send("quit\n")

      time.sleep(2)

      output = command.recv(65535)

      print(output.decode("ascii"))

ssh.close()