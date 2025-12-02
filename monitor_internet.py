import speedtest
import time
import csv
from datetime import datetime
import matplotlib.pyplot as plt
import os

# Configurações
intervalo = 3600  # intervalo entre testes em segundos (ex: 3600 = 1 hora)
arquivo_csv = "velocidade_internet.csv"
arquivo_grafico = "grafico_velocidade.png"

def testar_internet():
    st = speedtest.Speedtest()
    st.get_best_server()
    download = st.download() / 1_000_000  # em Mbps
    upload = st.upload() / 1_000_000      # em Mbps
    ping = st.results.ping
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"{agora} | Download: {download:.2f} Mbps | Upload: {upload:.2f} Mbps | Ping: {ping} ms")
    
    # Salvar no CSV
    with open(arquivo_csv, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([agora, f"{download:.2f}", f"{upload:.2f}", f"{ping}"])
    
    # Atualizar gráfico
    atualizar_grafico()

def atualizar_grafico():
    if not os.path.exists(arquivo_csv):
        return
    
    datas, downloads, uploads, pings = [], [], [], []
    
    with open(arquivo_csv, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # pular cabeçalho
        for row in reader:
            datas.append(row[0])
            downloads.append(float(row[1]))
            uploads.append(float(row[2]))
            pings.append(float(row[3]))
    
    plt.figure(figsize=(10, 6))
    plt.plot(datas, downloads, label='Download (Mbps)', marker='o')
    plt.plot(datas, uploads, label='Upload (Mbps)', marker='o')
    plt.plot(datas, pings, label='Ping (ms)', marker='o')
    plt.xticks(rotation=45)
    plt.xlabel("Data")
    plt.ylabel("Velocidade / Ping")
    plt.title("Monitoramento de Internet")
    plt.legend()
    plt.tight_layout()
    plt.savefig(arquivo_grafico)
    plt.close()

def main():
    # Criar cabeçalho do CSV se não existir
    try:
        with open(arquivo_csv, 'x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Data", "Download (Mbps)", "Upload (Mbps)", "Ping (ms)"])
    except FileExistsError:
        pass  # já existe
    
    while True:
        testar_internet()
        time.sleep(intervalo)

if __name__ == "__main__":
    main()
