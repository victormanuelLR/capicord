import json

permision_status = open("configs/permision_status_options.json").read()

permision_status_dir = json.loads(permision_status)

server_member_status = open("configs/server_member_status_options.json").read()

server_member_status_dir = json.loads(server_member_status)