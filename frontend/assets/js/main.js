// Custom Cursor Logic
document.addEventListener('DOMContentLoaded', () => {
    const cursor = document.createElement('div');
    cursor.classList.add('custom-cursor');
    document.body.appendChild(cursor);

    document.addEventListener('mousemove', (e) => {
        cursor.style.left = e.clientX + 'px';
        cursor.style.top = e.clientY + 'px';
    });

    const interactiveElements = document.querySelectorAll('a, button, .interactive');
    
    interactiveElements.forEach(el => {
        el.addEventListener('mouseenter', () => {
            cursor.classList.add('hover');
        });
        el.addEventListener('mouseleave', () => {
            cursor.classList.remove('hover');
        });
    });

    // Inject Checkout Modal
    const checkoutHTML = `
    <div id="checkout-modal">
        <div class="checkout-content">
            <h2>Complete Purchase</h2>
            <p>You are about to verify your payment through our secure luxury portal.</p>
            <div id="checkout-status"></div>
            <div class="checkout-actions">
                <button class="btn" id="close-checkout">Cancel</button>
                <button class="btn" id="process-payment" style="background-color: var(--accent-color); color: var(--bg-color);">Confirm Purchase</button>
            </div>
        </div>
    </div>`;
    document.body.insertAdjacentHTML('beforeend', checkoutHTML);

    const cartTrigger = document.querySelector('.cart-icon');
    const checkoutModal = document.getElementById('checkout-modal');
    const closeCheckoutBtn = document.getElementById('close-checkout');
    const processPaymentBtn = document.getElementById('process-payment');
    const checkoutStatus = document.getElementById('checkout-status');

    if (cartTrigger && checkoutModal) {
        cartTrigger.addEventListener('click', () => {
            const cart = getCart();
            if (cart.length === 0) {
                alert("Your cart is empty.");
                return;
            }
            checkoutModal.classList.add('active');
            checkoutStatus.textContent = '';
        });

        closeCheckoutBtn.addEventListener('click', () => {
            checkoutModal.classList.remove('active');
        });

        processPaymentBtn.addEventListener('click', async () => {
            const cart = getCart();
            if (cart.length === 0) return;

            processPaymentBtn.textContent = 'Processing...';
            processPaymentBtn.disabled = true;
            checkoutStatus.textContent = 'Verifying with bank...';
            checkoutStatus.style.color = 'var(--text-color)';

            try {
                const response = await fetch('/checkout', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        cart: cart,
                        payment_token: 'dummy_tok_123'
                    })
                });
                
                const result = await response.json();
                
                if (response.ok) {
                    checkoutStatus.innerHTML = `
                        <span style="color:var(--accent-color)">Payment Successful</span><br>
                        Receipt ID: ${result.transaction_id}
                    `;
                    localStorage.setItem('aura_cart', '[]');
                    updateCartCount();
                } else {
                    checkoutStatus.textContent = 'Payment failed. Please try again.';
                    checkoutStatus.style.color = 'red';
                }
            } catch (err) {
                checkoutStatus.textContent = 'An error occurred during payment processing.';
                checkoutStatus.style.color = 'red';
            } finally {
                processPaymentBtn.textContent = 'Confirm Purchase';
                processPaymentBtn.disabled = false;
            }
        });

        [closeCheckoutBtn, processPaymentBtn].forEach(btn => {
            btn.addEventListener('mouseenter', () => cursor && cursor.classList.add('hover'));
            btn.addEventListener('mouseleave', () => cursor && cursor.classList.remove('hover'));
        });
    }

    updateCartCount();
});

// Cart State Management
function getCart() {
    return JSON.parse(localStorage.getItem('aura_cart') || '[]');
}

function updateCartCount() {
    const cart = getCart();
    const count = cart.reduce((sum, item) => sum + item.quantity, 0);
    const countElements = document.querySelectorAll('.cart-count');
    countElements.forEach(el => {
        el.textContent = count;
        el.style.display = count > 0 ? 'flex' : 'none';
    });
}
