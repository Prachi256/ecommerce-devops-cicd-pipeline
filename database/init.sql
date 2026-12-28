CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    description TEXT,
    image VARCHAR(500)
);

INSERT INTO products (name, price, description, image)
VALUES
('Laptop', 50000, 'High performance laptop', 'laptop.jpg'),
('Headphones', 2000, 'Wireless headphones', 'headphones.jpg'),
('Smartphone', 25000, 'Latest smartphone', 'smartphone.jpg'),
('Smart Watch', 3500, 'Smart fitness watch', 'smartwatch.jpg');
