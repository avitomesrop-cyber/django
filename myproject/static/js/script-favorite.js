document.addEventListener("DOMContentLoaded", () => {
    const favContainer = document.getElementById("favorite-items");
    let favorites = JSON.parse(localStorage.getItem("favorites")) || [];
  
    if (favorites.length === 0) {
      favContainer.innerHTML = "<p>Избранных товаров нет.</p>";
    } else {
      favorites.forEach(item => {
        const div = document.createElement("div");
        div.className = "card";
        div.dataset.id = item.id;
  
        div.innerHTML = `
          <img src="images/heart.png" class="favorite-icon" alt="Удалить из избранного">
          <img src="${item.image}" class="card-image" alt="${item.title}">
          <h3 class="card-title">${item.title}</h3>
          <h4 class="card-brand">${item.brand}</h4>
          <p class="price">${item.price} ₽</p>
          <button class="add-to-cart">В корзину</button>
        `;
  
        const heart = div.querySelector(".favorite-icon");
        heart.addEventListener("click", () => {
          favorites = favorites.filter(fav => fav.id !== item.id);
          localStorage.setItem("favorites", JSON.stringify(favorites));
          location.reload(); 
        });
  
        const addToCartButton = div.querySelector(".add-to-cart");
        addToCartButton.addEventListener("click", () => {
          let cart = JSON.parse(localStorage.getItem("cart")) || [];
          const cartItem = {
            id: item.id,
            title: item.title,
            brand: item.brand,
            price: item.price,
            image: item.image,
            quantity: 1
          };
  
          const existingItem = cart.find(i => i.id === item.id);
          if (existingItem) {
            existingItem.quantity += 1;
          } else {
            cart.push(cartItem);
          }
  
          localStorage.setItem("cart", JSON.stringify(cart));
  
          alert(`${item.title} добавлен в корзину!`);
        });
  
        favContainer.appendChild(div);
      });
    }
  });
  