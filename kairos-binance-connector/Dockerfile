FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY dashboard_snapshot.py binance_http.py market_data.py market_intelligence.py macro_fibo.py cycle_phase.py total2_contract.py total2_bridge.py server.py ./
EXPOSE 10000
CMD ["python", "server.py"]
