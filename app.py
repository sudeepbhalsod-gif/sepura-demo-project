# Import the logging library built into Python
import logging

# Configure the logging system
logging.basicConfig(
    filename="app.log",      # Save logs into a file called app.log
    level=logging.INFO,       # Save INFO messages and above
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def greet_user(name):
    logging.info(f"greet_user called with name={name}")
    return f"Hello, {name}! Welcome to the Sepura demo project."



def add_numbers(number1, number2):
    try:
        logging.info(f"add_numbers called with {number1} and {number2}")
        return number1 + number2

    except Exception as error:
        logging.error(f"Error in add_numbers: {error}")
        raise



def is_even(number):
    logging.info(f"is_even called with number={number}")
    return number % 2 == 0


if __name__ == "__main__":
    print(greet_user("Chris"))
    print(add_numbers(5, 3))
    print(is_even(10))