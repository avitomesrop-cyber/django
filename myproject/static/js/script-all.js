function test() {
        const currencyItems = document.querySelectorAll(".currency-item");
        console.log(currencyItems)
        currencyItems.forEach(item => {
            console.log("123")
            item.addEventListener('click', function () {
                currencyItems.forEach(i => i.classList.remove('active'));
                this.classList.add('active');
            });
        });
    }