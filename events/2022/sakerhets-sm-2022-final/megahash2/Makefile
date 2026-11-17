
container:
	docker build -t ssm_megahash -f container/Dockerfile .

run: container
	docker run --rm -it -p8000:80 ssm_megahash:latest

container/html/megahash.js: *.tpl build.py generate_parameters.py
	python3 build.py

.PHONY: container run
