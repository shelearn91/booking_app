function addToCart(productId) {
  let cart = JSON.parse(localStorage.getItem('cart') || '[]');
  const existing = cart.find(item => item.product_id === productId);
  if (existing) {
    existing.quantity += 1;
  } else {
    cart.push({ product_id: productId, quantity: 1 });
  }
  localStorage.setItem('cart', JSON.stringify(cart));
  alert("Added to cart");
}
