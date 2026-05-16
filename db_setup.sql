-- ================================================
-- COVID-19 India Data Analysis Project
-- File 2: db_setup.sql
-- Run this in MySQL Workbench or phpMyAdmin FIRST
-- ================================================

-- Create database
CREATE DATABASE IF NOT EXISTS covid_db;
USE covid_db;

-- Drop table if exists (for clean re-run)
DROP TABLE IF EXISTS covid_data;

-- Create main table
CREATE TABLE covid_data (
    id                  INT AUTO_INCREMENT PRIMARY KEY,
    Date                DATE NOT NULL,
    State               VARCHAR(50) NOT NULL,
    Confirmed           INT DEFAULT 0,
    Recovered           INT DEFAULT 0,
    Deaths              INT DEFAULT 0,
    Active              INT DEFAULT 0,
    Tests_Conducted     INT DEFAULT 0,
    Vaccination_Dose1   BIGINT DEFAULT 0,
    Vaccination_Dose2   BIGINT DEFAULT 0,
    Population          BIGINT DEFAULT 0,
    Recovery_Rate       DECIMAL(5,2),
    Death_Rate          DECIMAL(5,2),
    Vaccination_Coverage DECIMAL(5,2)
);

-- Verify
SELECT 'Table covid_data created successfully!' AS Status;
