// Convert a numeric score (0-100) into a letter grade.

function letterGrade(score) {
  if (score >= 90) {
    return "A";
  } else if (score >= 80) {
    return "B";
  } else if (score >= 70) {
    return "C";
  } else if (score >= 50) {
    return "D";
  }
  return "F";
}

const scores = [95, 85, 72, 55, 30];

for (const score of scores) {
  console.log(`${score} -> ${letterGrade(score)}`);
}
