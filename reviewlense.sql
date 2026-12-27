CREATE DATABASE reviewlense_db;
USE reviewlense_db;

CREATE TABLE admins (
    admin_id    INT AUTO_INCREMENT PRIMARY KEY,
    fullname    VARCHAR(100) NOT NULL,
    username    VARCHAR(50)  NOT NULL UNIQUE,
    email       VARCHAR(100) NOT NULL UNIQUE,
    password    VARCHAR(64)  NOT NULL,          -- SHA2-256 hash
    role        ENUM('superadmin','admin') DEFAULT 'admin',
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login  TIMESTAMP NULL
);


CREATE TABLE users (
    user_id     INT AUTO_INCREMENT PRIMARY KEY,
    username    VARCHAR(50)  NOT NULL UNIQUE,
    fullname    VARCHAR(100) NOT NULL,
    email       VARCHAR(100) NOT NULL UNIQUE,
    phone       VARCHAR(20),
    city        VARCHAR(50),
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE products (
    product_id   INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category     VARCHAR(50),
    brand        VARCHAR(50),
    price        DECIMAL(10,2),
    added_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO admins (fullname, username, email, password, role) VALUES
('Super Admin',  'admin',   'admin@reviewlense.com',   SHA2('admin123', 256), 'superadmin'),
('Sara Malik',   'sara',    'sara@reviewlense.com',    SHA2('sara123',  256), 'admin'),
('Usman Ch',     'usman',   'usman@reviewlense.com',   SHA2('usman123', 256), 'admin');


INSERT INTO users (username, fullname, email, phone, city) VALUES
('ali_khan',     'Ali Khan',      'ali@example.com',    '0300-1234567', 'Karachi'),
('zara_ali',     'Zara Ali',      'zara@example.com',   '0301-2345678', 'Lahore'),
('bilal_ch',     'Bilal Chaudhry','bilal@example.com',  '0302-3456789', 'Islamabad'),
('nadia_r',      'Nadia Rashid',  'nadia@example.com',  '0303-4567890', 'Hyderabad');


INSERT INTO products (product_name, category, brand, price) VALUES
('Samsung Galaxy S24',         'Electronics',    'Samsung',  89999.00),
('Nike Air Max 2024',          'Footwear',       'Nike',     15999.00),
('Nescafe Gold Coffee',        'Food & Beverage','Nescafe',  1200.00),
('Sony WH-1000XM5 Headphones', 'Electronics',    'Sony',     45000.00),
('Haier 1.5 Ton AC',           'Home Appliances','Haier',    75000.00),
('Xiaomi Redmi Note 13',       'Electronics',    'Xiaomi',   42000.00),
('Adidas Ultraboost 22',       'Footwear',       'Adidas',   18500.00);

SELECT admin_id, fullname, username, role FROM admins;
SELECT user_id,  fullname, username, city FROM users;
SELECT product_id, product_name, category, price FROM products;
