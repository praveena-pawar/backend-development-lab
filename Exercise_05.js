// 5. Build Product API using Node.js (Express):  
// a. Create an Express server with endpoint /products returning a list of products.  
// b. Add POST endpoint to add a new product. 

const express = require('express');

const app = express();
const PORT = 3000;

// Middleware to read JSON data
app.use(express.json());

// Product list
let products = [
    {
        id: 1,
        name: "Laptop",
        price: 55000
    },
    {
        id: 2,
        name: "Mobile Phone",
        price: 25000
    },
    {
        id: 3,
        name: "Headphones",
        price: 2000
    }
];

// GET /products
app.get('/products', (req, res) => {
    res.json(products);
});

// POST /products
app.post('/products', (req, res) => {

    const newProduct = {
        id: products.length + 1,
        name: req.body.name,
        price: req.body.price
    };

    products.push(newProduct);

    res.status(201).json({
        message: "Product added successfully",
        product: newProduct
    });
});

// Start the server
app.listen(PORT, () => {
    console.log(`Server is running at http://localhost:${PORT}`);
});















// # const express = require('express');
// # const app = express();

// # app.use(express.json());

// # let products = [
// #     { id: 1, name: "Laptop", price: 50000 },
// #     { id: 2, name: "Mobile", price: 20000 },
// #     { id: 3, name: "Keyboard", price: 1000 }
// # ];

// # // GET - Display products
// # app.get('/products', (req, res) => {
// #     res.json(products);
// # });

// # // POST - Add product
// # app.post('/products', (req, res) => {
// #     const product = {
// #         id: products.length + 1,
// #         name: req.body.name,
// #         price: req.body.price
// #     };

// #     products.push(product);
// #     res.json({ message: "Product added successfully", product });
// # });

// # app.listen(3000, () => {
// #     console.log("Server running on port 3000");
// # });