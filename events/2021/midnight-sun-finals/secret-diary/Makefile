
all: dist.tgz docker

docker: src/app.py src/challenge.sqlite src/requirements.txt src/secret.py
	docker build -t secure_diary .

dist.tgz: app.py
	tar czf dist.tgz app.py

challenge.sqlite: dev/generate.py
	python3 dev/generate.py src/challenge.sqlite

test: dev/solution.py
	docker run --rm -d -p127.0.0.1:5000:5000 --name secure_diary_test secure_diary:latest
	sleep 3
	python3 dev/solution.py
	docker stop secure_diary_test

run:
	docker run --rm -it -p127.0.0.1:5000:5000 secure_diary:latest


.PHONY: docker all test run
