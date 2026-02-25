class Calculator:  # Define a class named Calculator to group all math operations together
    def __init__(self):  # Define the constructor method, called automatically when a Calculator object is created
        self.result = 0  # Initialize an instance variable "result" to 0, used to store the last computed value

    def add(self, a, b):  # Define the add method, accepting two operands a and b as parameters
        self.result = a + b  # Add a and b together and store the sum in the instance variable "result"
        return self.result  # Return the computed sum to the caller

    def sub(self, a, b):  # Define the sub method, accepting two operands a and b as parameters
        self.result = a - b  # Subtract b from a and store the difference in the instance variable "result"
        return self.result  # Return the computed difference to the caller

    def mult(self, a, b):  # Define the mult method, accepting two operands a and b as parameters
        self.result = a * b  # Multiply a by b and store the product in the instance variable "result"
        return self.result  # Return the computed product to the caller

    def div(self, a, b):  # Define the div method, accepting two operands a and b as parameters
        if b == 0:  # Check whether the divisor b is zero to prevent a division-by-zero error
            return "error"  # Return the string "error" to signal that division by zero is not allowed
        self.result = a / b  # Divide a by b and store the quotient in the instance variable "result"
        return self.result  # Return the computed quotient to the caller


calc = Calculator()  # Instantiate the Calculator class, creating a new Calculator object assigned to "calc"
print(calc.add(10, 5))  # Call the add method on the calc object with arguments 10 and 5, then print the result
