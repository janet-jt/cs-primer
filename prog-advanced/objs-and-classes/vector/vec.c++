#include <iostream> // For input/output streams (like std::cout)
#include <cmath>    // For mathematical functions like sqrt()
#include <cassert>  // For the assert() function for testing
#include <sstream>  // For ostringstream to help with string conversion

// The Vec class definition.
class Vec {
public:
    // Public member variables for the coordinates.
    double x, y;

    /**
     * @brief Constructor to initialize the vector's coordinates.
     * @param x_val The initial x-coordinate.
     * @param y_val The initial y-coordinate.
     */
    Vec(double x_val, double y_val) : x(x_val), y(y_val) {}

    /**
     * @brief Returns the magnitude (length) of the vector.
     * The 'const' keyword means this function does not modify the object's state.
     * @return The magnitude as a double.
     */
    double magnitude() const {
        return std::sqrt(x * x + y * y);
    }

    /**
     * @brief Overloads the multiplication operator (*) for scalar multiplication.
     * Creates a new Vec object scaled by a scalar value.
     * @param s The scalar multiplier.
     * @return A new Vec object representing the result.
     */
    Vec operator*(double s) const {
        return Vec(s * x, s * y);
    }

    /**
     * @brief Overloads the equality operator (==) to compare two vectors.
     * @param v2 The other vector to compare against.
     * @return True if both x and y coordinates are equal, false otherwise.
     */
    bool operator==(const Vec& v2) const {
        // Note: For floating-point numbers, a tolerance-based comparison is often better
        // in real-world applications, but for this direct translation, direct
        // comparison is used.
        return x == v2.x && y == v2.y;
    }

    /**
     * @brief Overloads the addition operator (+) for vector addition.
     * @param v2 The vector to add to the current one.
     * @return A new Vec object representing the sum.
     */
    Vec operator+(const Vec& v2) const {
        return Vec(x + v2.x, y + v2.y);
    }

    /**
     * @brief Overloads the subtraction operator (-) for vector subtraction.
     * @param v2 The vector to subtract from the current one.
     * @return A new Vec object representing the difference.
     */
    Vec operator-(const Vec& v2) const {
        return Vec(x - v2.x, y - v2.y);
    }

    /**
     * @brief Overloads the unary minus operator (-) for vector negation.
     * @return A new Vec object with both coordinates negated.
     */
    Vec operator-() const {
        return Vec(-x, -y);
    }
};

/**
 * @brief Overloads the stream insertion operator (<<) for printing Vec objects.
 * This is the C++ equivalent of Python's __str__ method.
 * It must be a non-member function to work with std::ostream on the left side.
 * @param os The output stream (e.g., std::cout).
 * @param v The Vec object to print.
 * @return A reference to the output stream.
 */
std::ostream& operator<<(std::ostream& os, const Vec& v) {
    os << '<' << v.x << ", " << v.y << '>';
    return os;
}

// The main function, equivalent to Python's `if __name__ == '__main__':` block.
int main() {
    // Create vector instances.
    Vec v1(3, 2);
    Vec v2(1, 1);
    Vec v3(3, 4);

    // Print a vector to demonstrate the << operator overload.
    std::cout << "v1 is: " << v1 << std::endl;
    std::cout << "v1 + v2 is: " << v1 + v2 << std::endl;

    // Assertions to verify the correctness of the implementation.
    // The program will terminate with an error if any assertion fails.
    assert(v2.magnitude() == std::sqrt(2.0));
    assert(v3.magnitude() == 5);
    assert((v1 * 2) == Vec(6, 4));
    assert((v1 + v2) == Vec(4, 3));
    assert((v1 - v2) == Vec(2, 1));
    assert(-v1 == Vec(-3, -2));

    // If all assertions pass, print "ok".
    std::cout << "ok" << std::endl;

    return 0; // Return 0 to indicate successful execution.
}
