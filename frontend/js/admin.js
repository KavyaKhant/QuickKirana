// Admin helper functions

function confirmDelete(itemName) {
  return confirm('Are you sure you want to delete "' + itemName + '"?');
}

function formatCurrency(amount) {
  return '₹' + amount;
}