FROM temporalio/temporal:1.4.1 AS cli
FROM python:3.12-slim
RUN --mount=from=cli,source=/,target=/cli cp "$(find /cli -type f -name temporal | head -1)" /usr/local/bin/temporal
WORKDIR /lab
COPY requirements.txt .
RUN pip install --only-binary=:all: --no-cache-dir -r requirements.txt
COPY demo.py flow.py test_demo.py start.sh ./
ENV USER=portfolio HOME=/tmp PYTHONDONTWRITEBYTECODE=1
USER 10001
ENTRYPOINT ["sh","start.sh"]
CMD ["python","demo.py"]
