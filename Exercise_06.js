// 6. Add Middleware and Validation 

const express = require("express");

const app = express();

// Middleware to read JSON data
app.use(express.json());

// Middleware to log request method and URL
app.use((req, res, next) => {
    console.log("Method:", req.method);
    console.log("URL:", req.url);
    next();
});

// Product list
let products = [
    {
        id: 1,
        name: "Laptop",
        price: 50000
    },
    {
        id: 2,
        name: "Mouse",
        price: 500
    }
];

// GET all products
app.get("/products", (req, res) => {
    res.json(products);
});

// POST new product
app.post("/products", (req, res) => {

    const { name, price } = req.body;

    // Validation
    if (!name || name.trim() === "") {
        return res.status(400).json({
            error: "Product name is required"
        });
    }

    if (price <= 0 || price === undefined) {
        return res.status(400).json({
            error: "Price must be greater than 0"
        });
    }

    const newProduct = {
        id: products.length + 1,
        name: name,
        price: price
    };

    products.push(newProduct);

    res.status(201).json({
        message: "Product added successfully",
        product: newProduct
    });
});

// Start server
app.listen(3000, () => {
    console.log("Server is running on http://localhost:3000");
});