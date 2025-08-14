const container = document.getElementById('cart-container');
const totalPriceElement = document.getElementById('total-price');

let cart = JSON.parse(localStorage.getItem('cart')) || [];

function updateTotal() {
    const total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
    totalPriceElement.textContent = `${total.toFixed(2)} ₽`;
}

function renderCart() {
    container.innerHTML = '';

    const existingBuyButton = document.querySelector('.buy-btn');
    if (existingBuyButton) existingBuyButton.remove();

    if (cart.length === 0) {
        container.innerHTML = "<p>Корзина пуста</p>";
        totalPriceElement.textContent = '0.00 ₽';
        return;
    }

    cart.forEach((item, index) => {
        const div = document.createElement('div');
        div.className = 'cart-item';

       
        const image = item.image || 'placeholder.jpg';
        const title = item.title || 'Без названия';
        const brand = item.brand || 'Неизвестно';
        const price = item.price || 0;
        const quantity = item.quantity || 1;

        div.innerHTML = `
            <img src="${image}" alt="${title}" class="cart-item-image">
            <div class="cart-info">
                <h3>${title}</h3>
                <p>Бренд: ${brand}</p>
                <p>Цена: ${price} ₽ × ${quantity} = ${(price * quantity).toFixed(2)} ₽</p>
                <div class="quantity-controls">
                    <button class="decrease" data-index="${index}">−</button>
                    <span>${quantity}</span>
                    <button class="increase" data-index="${index}">+</button>
                </div>
            </div>
            <button class="remove-btn" data-index="${index}">Удалить</button>
        `;
        container.appendChild(div);
    });

    
    document.querySelectorAll('.remove-btn').forEach(button => {
        button.addEventListener('click', () => {
            const index = button.dataset.index;
            cart.splice(index, 1);
            localStorage.setItem('cart', JSON.stringify(cart));
            renderCart();
        });
    });

    document.querySelectorAll('.increase').forEach(button => {
        button.addEventListener('click', () => {
            const index = button.dataset.index;
            cart[index].quantity += 1;
            localStorage.setItem('cart', JSON.stringify(cart));
            renderCart();
        });
    });

    
    document.querySelectorAll('.decrease').forEach(button => {
        button.addEventListener('click', () => {
            const index = button.dataset.index;
            cart[index].quantity -= 1;
            if (cart[index].quantity <= 0) {
                cart.splice(index, 1);
            }
            localStorage.setItem('cart', JSON.stringify(cart));
            renderCart();
        });
    });

    updateTotal();


    const buyButton = document.createElement('button');
    buyButton.className = 'buy-btn';
    buyButton.textContent = `Купить за ${totalPriceElement.textContent}`;
    buyButton.addEventListener('click', () => {
        if (cart.length === 0) return;

        const deliveries = JSON.parse(localStorage.getItem('deliveries')) || [];
        deliveries.push({
            id: Date.now(),
            items: cart,
            date: new Date().toLocaleString()
        });

        localStorage.setItem('deliveries', JSON.stringify(deliveries));

        cart = [];
        localStorage.setItem('cart', JSON.stringify(cart));
        renderCart();
    });

    container.appendChild(buyButton);
}


renderCart();
