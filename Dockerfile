FROM python:3.12-slim

# Poetry 설치
RUN curl -sSL https://install.python-poetry.org | python3 -

# 환경변수 추가
ENV PATH="$HOME/.local/bin:$PATH"

WORKDIR /app

# Poetry 설정
COPY pyproject.toml poetry.lock ./
RUN poetry config virtualenvs.create false \
    && poetry install --no-dev --no-interaction --no-ansi

# 코드 복사
COPY ./app ./app

# 환경 변수 파일 (옵션)
COPY .env.production ./

ENV ENV_FILE=".env.production"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
