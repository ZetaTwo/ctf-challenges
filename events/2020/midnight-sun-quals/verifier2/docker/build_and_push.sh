#!/bin/bash

$(aws ecr get-login --region eu-west-1 --no-include-email)
docker build -t 172002523750.dkr.ecr.eu-west-1.amazonaws.com/midnightsunctf-2020:verifier .
docker push 172002523750.dkr.ecr.eu-west-1.amazonaws.com/midnightsunctf-2020:verifier