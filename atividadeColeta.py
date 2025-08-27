import datetime
import pandas as pd
import psutil
import time

dicionario_dados=[]

intervalo_segundos=10
# duracao_minutos=1
# contador=(duracao_minutos*60)//intervalo_segundos

while(True):
    dados_coletados={
        "user": psutil.Process().username(),
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "CPU": psutil.cpu_percent(interval=0),
        "RAM": psutil.virtual_memory().percent,
        "DISC": psutil.disk_usage('C:\\').percent
    }
    dicionario_dados.append(dados_coletados)
    df=pd.DataFrame(dicionario_dados)
    df.to_csv("Dados.csv", encoding="utf-8", sep=";", index=False)
    time.sleep(intervalo_segundos)

# for i in range(contador):
#     dados_coletados={
#         "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
#         "CPU": psutil.cpu_percent(interval=0),
#         "RAM": psutil.virtual_memory(),
#         "DISC": psutil.disk_usage('C:\\')
#     }
#     time.sleep(intervalo_segundos)
