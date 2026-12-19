// Budget tracker helpers

function showBudgetWarning(total, budget) {
  if (total > budget) {
    return '⚠️ You have exceeded your monthly budget!';
  } else if (total > budget * 0.8) {
    return '⚠️ You are close to your monthly budget limit.';
  }
  return '✅ You are within your budget.';
}