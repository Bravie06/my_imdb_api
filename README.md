# Welcome to My Imdb Api
***

# My IMDb API

## Task  
The goal of this project is to develop a backend API that allows users to search for movies by genre using a CSV file containing more than 1000 movie records. The API must respond to HTTP GET requests and return the results in JSON format. The user will be able to query all movies of a specific genre like action, drama, comedy, etc. The application must be built using a lightweight web framework, such as Flask in Python, and must listen on port 8080.

## Description  
This project simulates a temporary solution while the IMDB website is down. The mission is to provide a backend service capable of filtering and returning movies by genre from a given CSV file. The project involves creating various routes such as `/action`, `/comedy`, `/romance`, or using query parameters like `?genre=drama`, which all return relevant movie lists in JSON. The application mimics part of IMDB functionality and is a great exercise in building a functional backend without a database, relying only on CSV parsing and RESTful routing.

## Installation  
To install and run this project locally, follow these steps:  
1. Make sure Python 3 is installed on your machine.  
2. Install Flask by running the command: `pip install flask`  
3. Download the provided CSV file and place it in your project folder.  
4. Clone or copy the Python file containing the backend logic to the same directory.  
5. Run the server using: `python app.py` (or the file you created).  
6. Make sure your server is listening on `0.0.0.0:8080` if hosted remotely (for Qwasar platform).  

## Usage  
Once the server is running, you can access it in your browser or via curl using the following routes:  
- `/` with query param `genre`, e.g., `http://localhost:8080/?genre=action`  
- `/action`, `/comedy`, `/romance`, `/drama`, `/adventure`, etc.  

Example:  
```bash  
curl "http://localhost:8080/comedy"  
curl "http://localhost:8080/?genre=western"  

### The Core Team


<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img alt='Qwasar SV -- Software Engineering School's Logo' src='https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png' width='20px' /></span>

