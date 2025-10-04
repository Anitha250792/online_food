CREATE DATABASE food_db CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
CREATE USER 'food_user'@'localhost' IDENTIFIED BY 'strongpassword';
GRANT ALL PRIVILEGES ON food_db.* TO 'food_user'@'localhost';
FLUSH PRIVILEGES;