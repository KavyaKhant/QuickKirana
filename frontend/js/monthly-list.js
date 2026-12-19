// Monthly list helper functions (used by monthly-list.html)

var MONTHLY_BUDGET = 5000;

function calculateMonthlyTotal(list) {
  var total = 0;
  for (var i = 0; i < list.length; i++) {
    total += list[i].price * list[i].qty;
  }
  return total;
}

function getBudgetPercent(total) {
  var percent = (total / MONTHLY_BUDGET) * 100;
  if (percent > 100) percent = 100;
  return percent;
}

function isOverBudget(total) {
  return total > MONTHLY_BUDGET;
}