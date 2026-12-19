// One-tap reorder logic

function reorderFromList(monthlyList) {
  if (monthlyList.length === 0) {
    alert('Your monthly list is empty.');
    return;
  }

  var total = 0;
  for (var i = 0; i < monthlyList.length; i++) {
    total += monthlyList[i].price * monthlyList[i].qty;
  }

  var confirmMsg = 'Reorder ' + monthlyList.length + ' items for ₹' + total + '?';
  if (confirm(confirmMsg)) {
    alert('✅ Items added to cart!');
    window.location.href = 'cart.html';
  }
}