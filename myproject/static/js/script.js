//корзина
document.addEventListener("DOMContentLoaded", function () {
    const buttons = document.querySelectorAll('.add-to-cart');
    let cart = JSON.parse(localStorage.getItem('cart')) || [];

    function findItem(productId) {
        return cart.find(item => item.id === productId);
    }

    function updateButton(button, productId) {
        const inCart = findItem(productId);
        if (inCart) {
            button.textContent = `Убрать (×${inCart.quantity})`;
            button.classList.add('in-cart');
        } else {
            button.textContent = 'В корзину';
            button.classList.remove('in-cart');
        }
    }

    buttons.forEach(button => {
        const card = button.closest('.card');
        const product = {
            id: card.dataset.id,
            title: card.dataset.title,
            brand: card.dataset.brand,
            price: parseFloat(card.dataset.price),
            image: card.dataset.image
        };

        updateButton(button, product.id);

            button.addEventListener('click', function () {
            const existing = findItem(product.id);
            if (existing) {
                cart = cart.filter(item => item.id !== product.id);
            } else {
                product.quantity = 1;
                cart.push(product);
            }

            localStorage.setItem('cart', JSON.stringify(cart));
            updateButton(button, product.id);
        });

        
        button.addEventListener('contextmenu', function (e) {
            e.preventDefault();
            const existing = findItem(product.id);
            if (existing) {
                existing.quantity += 1;
            } else {
                product.quantity = 1;
                cart.push(product);
            }

            localStorage.setItem('cart', JSON.stringify(cart));
            updateButton(button, product.id);
        });
    });
});

//избранное
document.addEventListener("DOMContentLoaded", () => {
    const cards = document.querySelectorAll(".card");
    let favorites = JSON.parse(localStorage.getItem("favorites")) || [];
  
    // Обработка иконки избранного и добавление/удаление из избранного
    cards.forEach(card => {
      const id = card.dataset.id;
      const icon = card.querySelector(".favorite-icon");
  
      // Устанавливаем правильную иконку для каждого товара (сердце пустое или закрашенное)
      const isFavorite = favorites.some(item => item.id === id);
      icon.src = isFavorite ? "{% static 'images/heart.png' %}" : "{% static 'images/hert.png' %}";
  
      // Обработчик для добавления/удаления товара из избранного
      icon.addEventListener("click", () => {
        const item = {
          id,
          title: card.dataset.title,
          brand: card.dataset.brand,
          price: card.dataset.price,
          image: card.dataset.image,
        };
  
        const index = favorites.findIndex(i => i.id === id);
  
        if (index === -1) {
          // Добавляем товар в избранное
          favorites.push(item);
          icon.src = "{% static 'images/heart.png' %}"; // меняем иконку на закрашенное сердце
        } else {
          // Удаляем товар из избранного
          favorites.splice(index, 1);
          icon.src = "{% static 'images/hert.png' %}"; // меняем иконку на пустое сердце
        }
  
        // Сохраняем обновленный список избранных товаров в localStorage
        localStorage.setItem("favorites", JSON.stringify(favorites));
      });
    });
  });
  