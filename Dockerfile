FROM python:3.11-slim

WORKDIR /app
COPY paeltie_allfields_mcp.py /app
RUN pip install flask requests

CMD ["python", "paeltie_allfields_mcp.py"]