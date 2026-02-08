build:
	docker build -t adk-tw-law .

run:
	docker run --env-file .env -p 8000:8000 adk-tw-law

dev:
	adk web . --reload_agents

test:
	python -m tests.test_tools

install:
	pip install -r requirements.txt
