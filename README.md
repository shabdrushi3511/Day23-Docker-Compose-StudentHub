\# Day 23 - StudentHub Multi-Container Application using Docker Compose



\## Project Overview



This project demonstrates how to build and run a multi-container application using Docker Compose.



The application contains two services:



1\. Frontend - Nginx web server displaying the StudentHub website.

2\. Backend - Python HTTP server providing application information through an API.



Both containers communicate using Docker Compose's default network.



\## Architecture



User Browser

&#x20;    |

localhost:8080

&#x20;    |

Frontend Container (Nginx)

&#x20;    |

Docker Network

&#x20;    |

Backend Container (Python)

&#x20;    |

Port 5000



\## Technologies Used



\- Docker

\- Docker Compose

\- Python 3.12

\- Nginx

\- HTML

\- YAML



\## How to Run



Start the application:



&#x20;   docker compose up -d --build



Check containers:



&#x20;   docker compose ps



Frontend: http://localhost:8080



Backend: http://localhost:5000



View logs:



&#x20;   docker compose logs



Stop application:



&#x20;   docker compose down



\## Learning Outcomes



\- Learned to manage multiple containers using Docker Compose.

\- Understood frontend and backend services.

\- Learned Docker networking and container communication.

\- Practiced port mapping and volume mounting.

\- Monitored containers and application logs.



Day 23 of 30 Days Cloud and DevOps Learning Challenge.

