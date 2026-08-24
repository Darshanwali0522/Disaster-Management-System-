-- Create database
CREATE DATABASE IF NOT EXISTS disaster_relief;
USE disaster_relief;

-- Create affected_individuals table
CREATE TABLE IF NOT EXISTS affected_individuals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    location VARCHAR(100) NOT NULL,
    needs TEXT NOT NULL,
    status ENUM('Pending', 'Assisted', 'In Progress') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create resources table
CREATE TABLE IF NOT EXISTS resources (
    id INT AUTO_INCREMENT PRIMARY KEY,
    type VARCHAR(100) NOT NULL,
    quantity INT NOT NULL,
    location VARCHAR(100) NOT NULL,
    status ENUM('Available', 'Depleted', 'Reserved') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create volunteers table
CREATE TABLE IF NOT EXISTS volunteers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    contact VARCHAR(20) NOT NULL,
    location VARCHAR(100) NOT NULL,
    availability ENUM('Available', 'Busy', 'Unavailable') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create aid_distributions table
CREATE TABLE IF NOT EXISTS aid_distributions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    resource_type VARCHAR(100) NOT NULL,
    quantity INT NOT NULL,
    distributed_to VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample data
INSERT INTO affected_individuals (name, age, location, needs, status) VALUES
('Maria Lopez', 34, 'Zone A', 'Food, Shelter', 'Pending'),
('John Smith', 45, 'Zone B', 'Medical Supplies', 'In Progress'),
('Amina Yusuf', 29, 'Zone C', 'Shelter', 'Assisted'),
('Chen Wei', 52, 'Zone A', 'Food', 'Pending'),
('Fatima Al-Sayed', 40, 'Zone D', 'Medical Supplies, Shelter', 'In Progress');

INSERT INTO resources (type, quantity, location, status) VALUES
('Food', 500, 'Warehouse 1', 'Available'),
('Shelter', 150, 'Warehouse 2', 'Reserved'),
('Medical Supplies', 300, 'Warehouse 3', 'Available'),
('Water', 1000, 'Warehouse 1', 'Available'),
('Blankets', 200, 'Warehouse 2', 'Depleted');

INSERT INTO volunteers (name, contact, location, availability) VALUES
('Carlos Mendoza', '+1 555-123-4567', 'Zone A', 'Available'),
('Sara Kim', '+1 555-987-6543', 'Zone B', 'Busy'),
('David Brown', '+1 555-234-5678', 'Zone C', 'Available'),
('Lina Patel', '+1 555-345-6789', 'Zone D', 'Unavailable'),
('Mohamed Hassan', '+1 555-456-7890', 'Zone A', 'Available');

INSERT INTO aid_distributions (resource_type, quantity, distributed_to, date) VALUES
('Food', 100, 'Maria Lopez', '2024-06-01'),
('Shelter', 20, 'Amina Yusuf', '2024-06-02'),
('Medical Supplies', 50, 'John Smith', '2024-06-03'),
('Water', 200, 'Zone B Community', '2024-06-04'),
('Blankets', 30, 'Zone D Families', '2024-06-05');