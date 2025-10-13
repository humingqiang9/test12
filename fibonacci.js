// Function to generate Fibonacci sequence up to n terms
function fibonacciSequence(n) {
  if (n <= 0) {
    return []; // Return an empty array for non-positive n
  } else if (n === 1) {
    return [0]; // Return [0] for n = 1
  } else {
    const sequence = [0, 1]; // Initialize the sequence with the first two numbers
    for (let i = 2; i < n; i++) {
      // Calculate the next number as the sum of the previous two
      sequence[i] = sequence[i - 1] + sequence[i - 2];
    }
    return sequence;
  }
}

// Example usage:
const n = 10; // Change this value to generate a different number of terms
console.log(`Fibonacci sequence up to ${n} terms:`, fibonacciSequence(n));
