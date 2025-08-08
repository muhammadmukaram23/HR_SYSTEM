-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Aug 08, 2025 at 09:22 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `hr_system`
--

-- --------------------------------------------------------

--
-- Table structure for table `attendance`
--

CREATE TABLE `attendance` (
  `attendance_id` int(11) NOT NULL,
  `employee_id` int(11) NOT NULL,
  `attendance_date` date NOT NULL,
  `check_in` time DEFAULT NULL,
  `check_out` time DEFAULT NULL,
  `status` enum('Present','Absent','Leave') DEFAULT 'Present',
  `remarks` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `attendance`
--

INSERT INTO `attendance` (`attendance_id`, `employee_id`, `attendance_date`, `check_in`, `check_out`, `status`, `remarks`) VALUES
(1, 1, '2023-06-01', '08:55:00', '17:05:00', 'Present', NULL),
(2, 1, '2023-06-02', '08:58:00', '17:10:00', 'Present', NULL),
(3, 1, '2023-06-05', '09:02:00', '17:00:00', 'Present', 'Late arrival'),
(4, 1, '2023-06-06', '08:50:00', '16:55:00', 'Present', NULL),
(5, 1, '2023-06-07', '08:45:00', '17:15:00', 'Present', NULL),
(6, 2, '2023-06-01', '08:30:00', '17:30:00', 'Present', NULL),
(7, 2, '2023-06-02', '08:35:00', '17:25:00', 'Present', NULL),
(8, 2, '2023-06-05', '08:40:00', '17:20:00', 'Present', NULL),
(9, 2, '2023-06-06', '08:32:00', '17:28:00', 'Present', NULL),
(10, 2, '2023-06-07', '08:28:00', '17:35:00', 'Present', NULL),
(11, 3, '2023-06-01', '09:15:00', '18:00:00', 'Present', 'Flexible hours'),
(12, 3, '2023-06-02', '09:20:00', '18:10:00', 'Present', 'Flexible hours'),
(13, 3, '2023-06-05', '09:10:00', '18:05:00', 'Present', 'Flexible hours'),
(14, 3, '2023-06-06', '09:25:00', '18:15:00', 'Present', 'Flexible hours'),
(15, 3, '2023-06-07', '09:30:00', '18:20:00', 'Present', 'Flexible hours'),
(16, 4, '2023-06-01', '08:50:00', '17:10:00', 'Present', NULL),
(17, 4, '2023-06-02', '08:55:00', '17:05:00', 'Present', NULL),
(18, 4, '2023-06-05', '09:05:00', '17:15:00', 'Present', 'Late arrival'),
(19, 4, '2023-06-06', '08:45:00', '17:00:00', 'Present', NULL),
(20, 4, '2023-06-07', '08:40:00', '17:20:00', 'Present', NULL),
(21, 5, '2023-06-01', '08:20:00', '16:50:00', 'Present', 'Left early'),
(22, 5, '2023-06-02', '08:25:00', '16:55:00', 'Present', 'Left early'),
(23, 5, '2023-06-05', '08:30:00', '17:00:00', 'Present', NULL),
(24, 5, '2023-06-06', '08:35:00', '17:05:00', 'Present', NULL),
(25, 5, '2023-06-07', '08:40:00', '17:10:00', 'Present', NULL),
(26, 6, '2023-06-01', '08:45:00', '17:15:00', 'Present', NULL),
(27, 6, '2023-06-02', '08:50:00', '17:20:00', 'Present', NULL),
(28, 6, '2023-06-05', '08:55:00', '17:25:00', 'Present', NULL),
(29, 6, '2023-06-06', '08:40:00', '17:10:00', 'Present', NULL),
(30, 6, '2023-06-07', '08:35:00', '17:05:00', 'Present', NULL),
(31, 7, '2023-06-01', '09:00:00', '17:30:00', 'Present', NULL),
(32, 7, '2023-06-02', '09:05:00', '17:35:00', 'Present', NULL),
(33, 7, '2023-06-05', '09:10:00', '17:40:00', 'Present', NULL),
(34, 7, '2023-06-06', '09:15:00', '17:45:00', 'Present', NULL),
(35, 7, '2023-06-07', '09:20:00', '17:50:00', 'Present', NULL),
(36, 8, '2023-06-01', '08:55:00', '17:05:00', 'Present', NULL),
(37, 8, '2023-06-02', '08:50:00', '17:00:00', 'Present', NULL),
(38, 8, '2023-06-05', '08:45:00', '16:55:00', 'Present', NULL),
(39, 8, '2023-06-06', '08:40:00', '16:50:00', 'Present', NULL),
(40, 8, '2023-06-07', '08:35:00', '16:45:00', 'Present', NULL),
(41, 9, '2023-06-01', '08:30:00', '16:45:00', 'Present', 'Left early'),
(42, 9, '2023-06-02', '08:35:00', '16:50:00', 'Present', 'Left early'),
(43, 9, '2023-06-05', '08:40:00', '16:55:00', 'Present', 'Left early'),
(44, 9, '2023-06-06', '08:45:00', '17:00:00', 'Present', NULL),
(45, 9, '2023-06-07', '08:50:00', '17:05:00', 'Present', NULL),
(46, 10, '2023-06-01', '08:55:00', '17:10:00', 'Present', NULL),
(47, 10, '2023-06-02', '09:00:00', '17:15:00', 'Present', NULL),
(48, 10, '2023-06-05', '09:05:00', '17:20:00', 'Present', NULL),
(49, 10, '2023-06-06', '09:10:00', '17:25:00', 'Present', NULL),
(50, 10, '2023-06-07', '09:15:00', '17:30:00', 'Present', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `departments`
--

CREATE TABLE `departments` (
  `department_id` int(11) NOT NULL,
  `department_name` varchar(100) NOT NULL,
  `location` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `departments`
--

INSERT INTO `departments` (`department_id`, `department_name`, `location`) VALUES
(1, 'Human Resources', 'Floor 1, West Wing'),
(2, 'Finance', 'Floor 2, East Wing'),
(3, 'Information Technology', 'Floor 3, Central Wing'),
(4, 'Marketing', 'Floor 1, North Wing'),
(5, 'Operations', 'Floor 2, South Wing'),
(6, 'Sales', 'Floor 1, East Wing'),
(7, 'Research and Development', 'Floor 4, Central Wing');

-- --------------------------------------------------------

--
-- Table structure for table `employees`
--

CREATE TABLE `employees` (
  `employee_id` int(11) NOT NULL,
  `first_name` varchar(50) NOT NULL,
  `last_name` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone_number` varchar(20) DEFAULT NULL,
  `hire_date` date NOT NULL,
  `job_title` varchar(100) NOT NULL,
  `department_id` int(11) DEFAULT NULL,
  `salary` decimal(10,2) DEFAULT NULL,
  `manager_id` int(11) DEFAULT NULL,
  `status` enum('Active','Inactive') DEFAULT 'Active'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `employees`
--

INSERT INTO `employees` (`employee_id`, `first_name`, `last_name`, `email`, `phone_number`, `hire_date`, `job_title`, `department_id`, `salary`, `manager_id`, `status`) VALUES
(1, 'John', 'Smith', 'john.smith@company.com', '555-0101', '2015-06-15', 'HR Manager', 1, 85000.00, NULL, 'Active'),
(2, 'Sarah', 'Johnson', 'sarah.johnson@company.com', '555-0102', '2017-03-22', 'Finance Manager', 2, 92000.00, NULL, 'Active'),
(3, 'Michael', 'Williams', 'michael.williams@company.com', '555-0103', '2016-11-05', 'IT Director', 3, 110000.00, NULL, 'Active'),
(4, 'Emily', 'Brown', 'emily.brown@company.com', '555-0104', '2018-09-12', 'Marketing Specialist', 4, 65000.00, NULL, 'Active'),
(5, 'David', 'Jones', 'david.jones@company.com', '555-0105', '2019-01-30', 'Operations Supervisor', 5, 78000.00, NULL, 'Active'),
(6, 'Jennifer', 'Garcia', 'jennifer.garcia@company.com', '555-0106', '2020-04-18', 'Sales Representative', 6, 55000.00, NULL, 'Active'),
(7, 'Robert', 'Miller', 'robert.miller@company.com', '555-0107', '2017-07-25', 'Senior Developer', 3, 95000.00, 3, 'Active'),
(8, 'Jessica', 'Davis', 'jessica.davis@company.com', '555-0108', '2018-02-14', 'HR Associate', 1, 60000.00, 1, 'Active'),
(9, 'Daniel', 'Rodriguez', 'daniel.rodriguez@company.com', '555-0109', '2019-05-09', 'Accountant', 2, 70000.00, 2, 'Active'),
(10, 'Amanda', 'Martinez', 'amanda.martinez@company.com', '555-0110', '2020-08-03', 'Marketing Coordinator', 4, 58000.00, 4, 'Active'),
(11, 'James', 'Hernandez', 'james.hernandez@company.com', '555-0111', '2021-01-15', 'IT Support', 3, 52000.00, 3, 'Active'),
(12, 'Linda', 'Lopez', 'linda.lopez@company.com', '555-0112', '2018-10-22', 'Operations Analyst', 5, 67000.00, 5, 'Active'),
(13, 'William', 'Gonzalez', 'william.gonzalez@company.com', '555-0113', '2019-03-11', 'Sales Manager', 6, 82000.00, NULL, 'Active'),
(14, 'Elizabeth', 'Wilson', 'elizabeth.wilson@company.com', '555-0114', '2020-06-30', 'Junior Developer', 3, 65000.00, 3, 'Active'),
(15, 'Christopher', 'Anderson', 'christopher.anderson@company.com', '555-0115', '2021-02-18', 'HR Assistant', 1, 48000.00, 1, 'Active'),
(16, 'Ashley', 'Thomas', 'ashley.thomas@company.com', '555-0116', '2017-12-05', 'Financial Analyst', 2, 75000.00, 2, 'Active'),
(17, 'Matthew', 'Taylor', 'matthew.taylor@company.com', '555-0117', '2018-04-19', 'Marketing Manager', 4, 88000.00, NULL, 'Active'),
(18, 'Olivia', 'Moore', 'olivia.moore@company.com', '555-0118', '2019-07-22', 'Operations Manager', 5, 91000.00, NULL, 'Active'),
(19, 'Andrew', 'Jackson', 'andrew.jackson@company.com', '555-0119', '2020-09-14', 'Sales Executive', 6, 60000.00, 13, 'Active'),
(20, 'Sophia', 'Martin', 'sophia.martin@company.com', '555-0120', '2021-03-08', 'UI/UX Designer', 3, 72000.00, 3, 'Active');

-- --------------------------------------------------------

--
-- Table structure for table `leave_requests`
--

CREATE TABLE `leave_requests` (
  `leave_id` int(11) NOT NULL,
  `employee_id` int(11) NOT NULL,
  `leave_type` enum('Sick Leave','Casual Leave','Annual Leave','Maternity Leave') NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date NOT NULL,
  `reason` varchar(255) DEFAULT NULL,
  `status` enum('Pending','Approved','Rejected') DEFAULT 'Pending'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `leave_requests`
--

INSERT INTO `leave_requests` (`leave_id`, `employee_id`, `leave_type`, `start_date`, `end_date`, `reason`, `status`) VALUES
(1, 5, 'Annual Leave', '2023-06-12', '2023-06-16', 'Family vacation', 'Approved'),
(2, 12, 'Sick Leave', '2023-06-08', '2023-06-09', 'Flu', 'Approved'),
(3, 15, 'Casual Leave', '2023-06-19', '2023-06-19', 'Personal matters', 'Approved'),
(4, 18, 'Annual Leave', '2023-06-26', '2023-06-30', 'Travel plans', 'Pending'),
(5, 7, 'Sick Leave', '2023-06-15', '2023-06-16', 'Doctor appointment', 'Approved'),
(6, 3, 'Annual Leave', '2023-06-22', '2023-06-23', 'Short break', 'Approved'),
(7, 9, 'Casual Leave', '2023-06-14', '2023-06-14', 'Family event', 'Approved'),
(8, 11, 'Sick Leave', '2023-06-05', '2023-06-07', 'Severe cold', 'Approved'),
(9, 14, 'Annual Leave', '2023-06-20', '2023-06-22', 'Personal time off', 'Pending'),
(10, 17, 'Maternity Leave', '2023-06-01', '2023-08-31', 'Maternity leave', 'Approved');

-- --------------------------------------------------------

--
-- Table structure for table `payroll`
--

CREATE TABLE `payroll` (
  `payroll_id` int(11) NOT NULL,
  `employee_id` int(11) NOT NULL,
  `salary_month` year(4) NOT NULL,
  `month_number` tinyint(4) NOT NULL,
  `basic_salary` decimal(10,2) NOT NULL,
  `allowances` decimal(10,2) DEFAULT 0.00,
  `deductions` decimal(10,2) DEFAULT 0.00,
  `net_salary` decimal(10,2) GENERATED ALWAYS AS (`basic_salary` + `allowances` - `deductions`) STORED,
  `payment_date` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `payroll`
--

INSERT INTO `payroll` (`payroll_id`, `employee_id`, `salary_month`, `month_number`, `basic_salary`, `allowances`, `deductions`, `payment_date`) VALUES
(1, 1, '2023', 6, 85000.00, 5000.00, 12000.00, '2023-06-30'),
(2, 2, '2023', 6, 92000.00, 6000.00, 13500.00, '2023-06-30'),
(3, 3, '2023', 6, 110000.00, 8000.00, 18000.00, '2023-06-30'),
(4, 4, '2023', 6, 65000.00, 3000.00, 9000.00, '2023-06-30'),
(5, 5, '2023', 6, 78000.00, 4000.00, 11000.00, '2023-06-30'),
(6, 6, '2023', 6, 55000.00, 2500.00, 7500.00, '2023-06-30'),
(7, 7, '2023', 6, 95000.00, 5500.00, 15000.00, '2023-06-30'),
(8, 8, '2023', 6, 60000.00, 3500.00, 8500.00, '2023-06-30'),
(9, 9, '2023', 6, 70000.00, 4500.00, 10000.00, '2023-06-30'),
(10, 10, '2023', 6, 58000.00, 3000.00, 8000.00, '2023-06-30'),
(11, 11, '2023', 6, 52000.00, 2500.00, 7000.00, '2023-06-30'),
(12, 12, '2023', 6, 67000.00, 3500.00, 9500.00, '2023-06-30'),
(13, 13, '2023', 6, 82000.00, 5000.00, 12500.00, '2023-06-30'),
(14, 14, '2023', 6, 65000.00, 4000.00, 9000.00, '2023-06-30'),
(15, 15, '2023', 6, 48000.00, 2000.00, 6000.00, '2023-06-30'),
(16, 16, '2023', 6, 75000.00, 4500.00, 11000.00, '2023-06-30'),
(17, 17, '2023', 6, 88000.00, 5500.00, 14000.00, '2023-06-30'),
(18, 18, '2023', 6, 91000.00, 6000.00, 14500.00, '2023-06-30'),
(19, 19, '2023', 6, 60000.00, 3500.00, 8500.00, '2023-06-30'),
(20, 20, '2023', 6, 72000.00, 4500.00, 10500.00, '2023-06-30');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `user_id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `role` enum('Admin','HR','Employee') NOT NULL,
  `employee_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`user_id`, `username`, `password_hash`, `role`, `employee_id`) VALUES
(1, 'admin', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Admin', NULL),
(2, 'hr_john', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'HR', 1),
(3, 'finance_sarah', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'HR', 2),
(4, 'it_michael', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'HR', 3),
(5, 'employee_robert', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Employee', 7),
(6, 'employee_jessica', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Employee', 8),
(7, 'employee_daniel', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Employee', 9),
(8, 'employee_amanda', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Employee', 10),
(9, 'employee_james', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Employee', 11),
(10, 'employee_linda', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Employee', 12);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `attendance`
--
ALTER TABLE `attendance`
  ADD PRIMARY KEY (`attendance_id`),
  ADD KEY `employee_id` (`employee_id`);

--
-- Indexes for table `departments`
--
ALTER TABLE `departments`
  ADD PRIMARY KEY (`department_id`);

--
-- Indexes for table `employees`
--
ALTER TABLE `employees`
  ADD PRIMARY KEY (`employee_id`),
  ADD UNIQUE KEY `email` (`email`),
  ADD KEY `department_id` (`department_id`),
  ADD KEY `manager_id` (`manager_id`);

--
-- Indexes for table `leave_requests`
--
ALTER TABLE `leave_requests`
  ADD PRIMARY KEY (`leave_id`),
  ADD KEY `employee_id` (`employee_id`);

--
-- Indexes for table `payroll`
--
ALTER TABLE `payroll`
  ADD PRIMARY KEY (`payroll_id`),
  ADD KEY `employee_id` (`employee_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`user_id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD KEY `employee_id` (`employee_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `attendance`
--
ALTER TABLE `attendance`
  MODIFY `attendance_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=51;

--
-- AUTO_INCREMENT for table `departments`
--
ALTER TABLE `departments`
  MODIFY `department_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `employees`
--
ALTER TABLE `employees`
  MODIFY `employee_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `leave_requests`
--
ALTER TABLE `leave_requests`
  MODIFY `leave_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `payroll`
--
ALTER TABLE `payroll`
  MODIFY `payroll_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `user_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `attendance`
--
ALTER TABLE `attendance`
  ADD CONSTRAINT `attendance_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employees` (`employee_id`);

--
-- Constraints for table `employees`
--
ALTER TABLE `employees`
  ADD CONSTRAINT `employees_ibfk_1` FOREIGN KEY (`department_id`) REFERENCES `departments` (`department_id`),
  ADD CONSTRAINT `employees_ibfk_2` FOREIGN KEY (`manager_id`) REFERENCES `employees` (`employee_id`);

--
-- Constraints for table `leave_requests`
--
ALTER TABLE `leave_requests`
  ADD CONSTRAINT `leave_requests_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employees` (`employee_id`);

--
-- Constraints for table `payroll`
--
ALTER TABLE `payroll`
  ADD CONSTRAINT `payroll_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employees` (`employee_id`);

--
-- Constraints for table `users`
--
ALTER TABLE `users`
  ADD CONSTRAINT `users_ibfk_1` FOREIGN KEY (`employee_id`) REFERENCES `employees` (`employee_id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
