// Delivery person helper functions

function confirmDelivery(orderId) {
  return confirm('Mark order #' + orderId + ' as delivered?');
}

function formatAddress(address) {
  return address.replace(/,/g, ', ');
}