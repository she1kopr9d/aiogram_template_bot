migrations:
	@read -p "🔧 Введите сообщение для миграции: " MSG; \
	docker-compose -f docker-compose.yml run app alembic revision --autogenerate -m "$$MSG"

migrate:
	docker-compose -f docker-compose.yml run app alembic upgrade head

build:
	docker-compose -f docker-compose.yml build

up:
	docker-compose -f docker-compose.yml up

down:
	docker-compose -f docker-compose.yml down

dbu: down build up