import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.environ.get("BOT_TOKEN")

K1_SERV1_IP = os.environ.get("K1_SERV1_IP")
K2_SERV1_IP = os.environ.get("K2_SERV1_IP")
K2_SERV2_IP = os.environ.get("K2_SERV2_IP")
K3_SERV1_IP = os.environ.get("K3_SERV1_IP")
K3_SERV2_IP = os.environ.get("K3_SERV2_IP")
DC_SERV1_IP = os.environ.get("DC_SERV1_IP")
DC_SERV2_IP = os.environ.get("DC_SERV2_IP")
DC_SERV3_IP = os.environ.get("DC_SERV3_IP")