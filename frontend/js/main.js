// Shared helper functions used across pages

// Simple cart stored in browser memory (demo)
var cartItems = [];

function saveCart() {
  localStorage.setItem('quickkirana_cart', JSON.stringify(cartItems));
}

function loadCart() {
  var saved = localStorage.getItem('quickkirana_cart');
  if (saved) {
    cartItems = JSON.parse(saved);
  }
}

function addToCart(product) {
  cartItems.push(product);
  saveCart();
  alert(product.name + ' added to cart!');
}

function clearCart() {
  cartItems = [];
  saveCart();
}