// Return the median of a list of numbers without changing the list.

function median(numbers) {
  const sorted = [...numbers].sort((a, b) => a - b);
  const middle = Math.floor(sorted.length / 2);

  if (sorted.length % 2 === 0) {
    return (sorted[middle - 1] + sorted[middle]) / 2;
  }
  return sorted[middle];
}

const responseTimes = [100, 9, 25, 3, 40];

console.log("Median:", median(responseTimes));
console.log("Original:", responseTimes);
