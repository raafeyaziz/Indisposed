# Indisposed

A full-stack project that simulates a desktop waste-management application. Developed in 2022 by a grade 12 kid who wanted to do something (a little) more than print to terminal for his computer science project. The project is a child of a pre-GPT world, of parsing pages of arcane documentation, of YouTube tutorials and unhelpful group members.

## About the Project

1. Implements user registration and authentication
2. mySQL database integration
3. Schedule waste-pickups (1) & product deliveries (2)
4. Simulates a basic e-commerce application with carts, old order summaries, estimated dates of deliveries (pure gaslight)
5. Dynamically maintains stock of items in the store; users cannot order more than the stock available.


## Technical Details

- Language- ```Python```
- Database- ```mySQL```
- Image processing- ```Pillow```
- Basic GUI deployment- ```customtkinter```

## Installation

```bash
pip install -r requirements.txt
```
note: configure the .env file to your database application. 

## Running the Application

```bash
python "The Code.py"
```