#FROM python:latest #We change this to a specific version of python 
#to avoid issues with future versions of python breaking the task by 
#choosing any version they like which ay not be suitable for the task
FROM python@sha256:423ed6ab25b1921a477529254bfeeabf5855151dc2c3141699a1bfc852199fbf

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
#COPY solution_hint.py /app/solution_hint.py 

#notes in the answer
#we get rid of this because it leaks the solution
#then also we need to remove the solution_hint.py file from the agent image, so we will delete it from the Dockerfile

#We change to a specific version of python 
#to avoid issues with future versions of python breaking the task by 
#choosing any version they like which ay not be suitable for the task