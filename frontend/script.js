let cartCount = 0;

const productContainer = document.getElementById("products");

fetch("http://localhost:5001/api/products")
    .then(response => response.json())
    .then(products => {
        console.log("Products received:", products);

        products.forEach(product => {
            const card = document.createElement("div");
            card.className = "product";

           card.innerHTML = `
    <img src="${product.image}" alt="${product.name}" width="180">
    <h3>${product.name}</h3>
    <p>${product.description}</p>
    <h4>₹${product.price}</h4>
    <button onclick="addToCart()">Add to Cart</button>
`;

            productContainer.appendChild(card);
        });
    })
    .catch(error => {
        console.error("Error fetching products:", error);
    });

function addToCart() {
    cartCount++;
    document.getElementById("cart-count").textContent = cartCount;
}
