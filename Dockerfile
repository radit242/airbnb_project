#set up python for image 
FROM python:3.10-slim 

#open a directory inside the image 
WORKDIR /app 

#copy requirements.txt 
COPY requirements.txt /app/ 

#install the reuired liabraries 
RUN pip install --no-cache-dir -r requirements.txt 

#copy all the other files 
COPY . /app/

#Default command 
CMD ["python", "scripts/pipeline.py"]
