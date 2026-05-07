document.addEventListener('DOMContentLoaded', () => {
    const productGrid = document.getElementById('product-grid');

    // Fetch and render products
    if (productGrid) {
        fetchProducts();
    }

    async function fetchProducts() {
        try {
            const response = await fetch('/products');
            const products = await response.json();
            
            products.forEach(p => {
                const card = document.createElement('div');
                card.className = 'product-card';
                card.innerHTML = `
                    <div class="product-image" style="background-image: url('${p.image_url}')"></div>
                    <div class="product-info">
                        <h3>${p.name}</h3>
                        <p class="price">$${p.price.toFixed(2)}</p>
                        <button class="btn add-to-cart" data-id="${p.id}">Add to Cart</button>
                    </div>
                `;
                productGrid.appendChild(card);
            });

            // Re-bind cursor for new buttons
            const cursor = document.querySelector('.custom-cursor');
            document.querySelectorAll('.add-to-cart').forEach(btn => {
                btn.addEventListener('mouseenter', () => cursor && cursor.classList.add('hover'));
                btn.addEventListener('mouseleave', () => cursor && cursor.classList.remove('hover'));
                btn.addEventListener('click', (e) => addToCart(e.target.dataset.id));
            });

        } catch (e) {
            console.error("Failed to load products", e);
            productGrid.innerHTML = '<p>Unable to load the boutique collection at this time.</p>';
        }
    }

    function addToCart(id) {
        const cart = getCart();
        const existing = cart.find(item => item.id === id);
        if (existing) {
            existing.quantity++;
        } else {
            cart.push({ id, quantity: 1 });
        }
        localStorage.setItem('aura_cart', JSON.stringify(cart));
        updateCartCount();
        
        // Visual feedback
        const btn = document.querySelector(`.add-to-cart[data-id="${id}"]`);
        if (btn) {
            const origText = btn.textContent;
            btn.textContent = 'Added';
            setTimeout(() => { btn.textContent = origText; }, 1000);
        }
    }

});
