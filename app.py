import os
import pymysql
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CERT_PATH = os.path.join(BASE_DIR, "aiven-ca.pem")


def get_connection():
   """Crea y devuelve una conexion SSL a MySQL."""
   host = os.environ.get("mysql-xxxxx.aivencloud.com", "5161").strip()
   user = os.environ.get("avnadmin", "").strip()
   password = os.environ.get("AVNS_Ynry9zJYE6LaM9zIwFy", "").strip()
   database = os.environ.get("MYSQL_DB", "defaultdb").strip() or "defaultdb"
   port_raw = os.environ.get("MYSQL_PORT", "3306").strip()

   if not all([host, user, password]):
       raise ValueError(
           "Faltan variables de entorno en Render: MYSQL_HOST, MYSQL_USER o MYSQL_PASSWORD."
       )

   if not os.path.exists(CERT_PATH):
       raise FileNotFoundError(
           f"No se encontro el certificado SSL en: {CERT_PATH}"
       )

   return pymysql.connect(
       host=host,
       port=int(port_raw) if port_raw.isdigit() else 3306,
       user=user,
       password=password,
       database=database,
       ssl={"ca": CERT_PATH},
       cursorclass=pymysql.cursors.DictCursor,
       charset="utf8mb4",
       connect_timeout=10,
   )

