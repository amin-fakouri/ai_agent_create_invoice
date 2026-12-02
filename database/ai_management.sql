-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Dec 02, 2026 at 11:40 AM
-- Server version: 9.1.0
-- PHP Version: 8.4.0

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `ai_management`
--

-- --------------------------------------------------------

--
-- Table structure for table `backup_invoice`
--

DROP TABLE IF EXISTS `backup_invoice`;
CREATE TABLE IF NOT EXISTS `backup_invoice` (
  `id` int NOT NULL AUTO_INCREMENT,
  `product_id` varchar(255) DEFAULT NULL,
  `user_name` varchar(255) DEFAULT NULL,
  `phone_number` varchar(255) DEFAULT NULL,
  `p_name` varchar(255) DEFAULT NULL,
  `p_price` int DEFAULT NULL,
  `p_code` varchar(255) DEFAULT NULL,
  `number_of_product_user` int DEFAULT NULL,
  `Status` varchar(255) DEFAULT NULL,
  `total_price` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `invoice`
--

DROP TABLE IF EXISTS `invoice`;
CREATE TABLE IF NOT EXISTS `invoice` (
  `id` int NOT NULL AUTO_INCREMENT,
  `product_id` varchar(255) DEFAULT NULL,
  `user_name` varchar(255) DEFAULT NULL,
  `phone_number` varchar(255) DEFAULT NULL,
  `p_name` varchar(255) DEFAULT NULL,
  `p_price` int DEFAULT NULL,
  `p_code` varchar(255) DEFAULT NULL,
  `number_of_product_user` int DEFAULT NULL,
  `Status` varchar(255) DEFAULT NULL,
  `total_price` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `invoice`
--

INSERT INTO `invoice` (`id`, `product_id`, `user_name`, `phone_number`, `p_name`, `p_price`, `p_code`, `number_of_product_user`, `Status`, `total_price`) VALUES
(1, '1', 'Af', '42', 'Samsung Galaxy A55', 25000000, '123456', 2, 'sale', 75000000),
(2, '1', 'Af', '42', 'Samsung Galaxy A55', 25000000, '123456', 2, 'sale', 75000000),
(3, '1', 'Af', '42', 'Samsung Galaxy A55', 25000000, '123456', 3, 'sale', 75000000),
(4, '1', 'Af', '42', 'Samsung Galaxy A55', 25000000, '123456', 3, 'sale', 75000000),
(5, '1', 'Af', '42', 'Samsung Galaxy A55', 25000000, '123456', 3, 'sale', 75000000),
(6, '1', 'Amin', '42469', 'Samsung Galaxy A55', 25000000, '123456', 3, 'sale', 125000000),
(7, '1', 'Amin', '42469', 'Samsung Galaxy A55', 25000000, '123456', 5, 'sale', 125000000),
(8, '1', 'Amin', '42469', 'Samsung Galaxy A55', 25000000, '123456', 1, 'sale', 25000000),
(9, '1', 'Amin', '42469', 'Samsung Galaxy A55', 25000000, '123456', 1, 'sale', 225000000),
(10, '1', 'Amin', '42469', 'Samsung Galaxy A55', 25000000, '123456', 1, 'sale', 225000000),
(11, '1', 'Ali', '09020921223', 'Samsung Galaxy A55', 25000000, '123456', 1, 'sale', 0),
(12, '1', 'Amy', '42469', 'Samsung Galaxy A55', 25000000, '123456', 1, 'sale', 0),
(13, '1', 'Amy', '42469', 'Samsung Galaxy A55', 25000000, '123456', 2, 'sale', 0),
(14, '1', 'Amy', '42469', 'Samsung Galaxy A55', 25000000, '123456', 2, 'sale', 50000000),
(15, '1', 'Karen', '3322', 'Samsung Galaxy A55', 25000000, '123456', 2, 'sale', 125000000),
(16, '1', 'Karen', '3322', 'Samsung Galaxy A55', 25000000, '123456', 3, 'sale', 125000000);

-- --------------------------------------------------------

--
-- Table structure for table `products`
--

DROP TABLE IF EXISTS `products`;
CREATE TABLE IF NOT EXISTS `products` (
  `id` int NOT NULL AUTO_INCREMENT,
  `p_name` varchar(255) DEFAULT NULL,
  `cat_name` varchar(255) DEFAULT NULL,
  `sub_name` varchar(255) DEFAULT NULL,
  `p_price` int DEFAULT NULL,
  `p_code` varchar(255) DEFAULT NULL,
  `p_description` text,
  `number_of_product` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `products`
--

INSERT INTO `products` (`id`, `p_name`, `cat_name`, `sub_name`, `p_price`, `p_code`, `p_description`, `number_of_product`) VALUES
(1, 'Samsung Galaxy A55', 'Mobile', 'Samsung', 25000000, '123456', 'Sleek design, powerful performance, immersive display, advanced camera system.', 15);

-- --------------------------------------------------------

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
CREATE TABLE IF NOT EXISTS `user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_name` varchar(255) DEFAULT NULL,
  `phone_number` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `user`
--

INSERT INTO `user` (`id`, `user_name`, `phone_number`) VALUES
(1, 'amin', '09050955555'),
(2, 'amir', '09051444444');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
