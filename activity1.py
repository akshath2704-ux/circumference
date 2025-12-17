import math

def calculate_circumference(radius):
    """Calculate the circumference of a circle given its radius."""
    return 2 * math.pi * radius

def main():
    # Example usage of the function
    radius = float(input("Enter the radius of the circle: "))
    circumference = calculate_circumference(radius)
    print(f"The circumference of the circle with radius {radius} is {circumference:.2f}")

if __name__ == "__main__":
    main()