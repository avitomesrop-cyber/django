const deliveryContainer = document.getElementById('delivery-container');

function renderDeliveries() {
    const deliveries = JSON.parse(localStorage.getItem('deliveries')) || [];
    deliveryContainer.innerHTML = '';

    if (deliveries.length === 0) {
        deliveryContainer.innerHTML = '<p>Нет активных доставок.</p>';
        return;
    }

    deliveries.forEach((delivery, deliveryIndex) => {
        const wrapper = document.createElement('div');
        wrapper.className = 'delivery-block';

        const deliveryTitle = document.createElement('h3');
        deliveryTitle.textContent = `Заказ от ${delivery.date}`;
        wrapper.appendChild(deliveryTitle);

        delivery.items.forEach((item, itemIndex) => {
            const div = document.createElement('div');
            div.className = 'cart-item'; 

            div.innerHTML = `
                <img src="${item.image}" alt="${item.title}">
                <div class="cart-info">
                    <h3>${item.title}</h3>
                    <p>Бренд: ${item.brand}</p>
                    <p>Цена: ${item.price} ₽ × ${item.quantity} = ${(item.price * item.quantity).toFixed(2)} ₽</p>
                </div>
            `;
            wrapper.appendChild(div);
        });

        const receivedBtn = document.createElement('button');
        receivedBtn.className = 'received-btn';
        receivedBtn.textContent = 'Заказ получен';
        receivedBtn.dataset.index = deliveryIndex;

        receivedBtn.addEventListener('click', function () {
            deliveries.splice(deliveryIndex, 1);
            localStorage.setItem('deliveries', JSON.stringify(deliveries));
            renderDeliveries();
        });

        wrapper.appendChild(receivedBtn);
        deliveryContainer.appendChild(wrapper);
    });
}

document.addEventListener("DOMContentLoaded", renderDeliveries);
