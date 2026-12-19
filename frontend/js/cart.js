// Cart page logic (can be used by cart.html)

function calculateCartTotal(items) {
  var total = 0;
  for (var i = 0; i < items.length; i++) {
    total += items[i].price * items[i].qty;
  }
  return total;
}