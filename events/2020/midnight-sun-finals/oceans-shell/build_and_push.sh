#!/bin/bash


$(aws ecr get-login --region eu-west-1 --no-include-email)
docker-compose build
docker push 172002523750.dkr.ecr.eu-west-1.amazonaws.com/midnightsunctf-2020:oceansshell_victim
docker push 172002523750.dkr.ecr.eu-west-1.amazonaws.com/midnightsunctf-2020:oceansshell_protector
