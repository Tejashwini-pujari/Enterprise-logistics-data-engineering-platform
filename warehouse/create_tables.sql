-- Enterprise Logistics Platform
-- Warehouse Table Creation Script


-- Create Schema

CREATE SCHEMA IF NOT EXISTS logistics_dw;


SET search_path TO logistics_dw;



-- ============================
-- Customer Dimension
-- ============================

CREATE TABLE IF NOT EXISTS dim_customer (

    customer_key INT IDENTITY(1,1),

    customer_id VARCHAR(50),

    customer_name VARCHAR(100),

    customer_type VARCHAR(50),

    city VARCHAR(100),

    state VARCHAR(100),

    pincode VARCHAR(20),

    start_date DATE,

    end_date DATE,

    is_current BOOLEAN,

    PRIMARY KEY(customer_key)

);



-- ============================
-- Vehicle Dimension
-- ============================

CREATE TABLE IF NOT EXISTS dim_vehicle (

    vehicle_key INT IDENTITY(1,1),

    vehicle_id VARCHAR(50),

    vehicle_type VARCHAR(50),

    model VARCHAR(100),

    capacity INT,

    registration_number VARCHAR(50),

    start_date DATE,

    end_date DATE,

    is_current BOOLEAN,

    PRIMARY KEY(vehicle_key)

);



-- ============================
-- Driver Dimension
-- ============================

CREATE TABLE IF NOT EXISTS dim_driver (

    driver_key INT IDENTITY(1,1),

    driver_id VARCHAR(50),

    driver_name VARCHAR(100),

    experience_years INT,

    license_type VARCHAR(50),

    city VARCHAR(100),

    start_date DATE,

    end_date DATE,

    is_current BOOLEAN,

    PRIMARY KEY(driver_key)

);



-- ============================
-- Location Dimension
-- ============================

CREATE TABLE IF NOT EXISTS dim_location (

    location_key INT IDENTITY(1,1),

    city VARCHAR(100),

    state VARCHAR(100),

    latitude DECIMAL(10,6),

    longitude DECIMAL(10,6),

    PRIMARY KEY(location_key)

);



-- ============================
-- Date Dimension
-- ============================

CREATE TABLE IF NOT EXISTS dim_date (

    date_key INT,

    full_date DATE,

    day INT,

    month INT,

    quarter INT,

    year INT,

    PRIMARY KEY(date_key)

);



-- ============================
-- Delivery Fact
-- ============================

CREATE TABLE IF NOT EXISTS fact_delivery (

    delivery_key INT IDENTITY(1,1),

    delivery_id VARCHAR(50),

    customer_key INT,

    vehicle_key INT,

    driver_key INT,

    location_key INT,

    date_key INT,

    delivery_status VARCHAR(50),

    delivery_duration_minutes INT,

    delay_minutes INT,

    PRIMARY KEY(delivery_key)

);



-- ============================
-- Vehicle Telemetry Fact
-- ============================

CREATE TABLE IF NOT EXISTS fact_vehicle_telemetry (

    telemetry_key INT IDENTITY(1,1),

    vehicle_key INT,

    date_key INT,

    fuel_level_percent DECIMAL(5,2),

    engine_temperature DECIMAL(5,2),

    speed_kmph DECIMAL(5,2),

    tire_pressure DECIMAL(5,2)

);



-- ============================
-- Route Analysis Fact
-- ============================

CREATE TABLE IF NOT EXISTS fact_route_analysis (

    route_key INT IDENTITY(1,1),

    vehicle_key INT,

    location_key INT,

    date_key INT,

    traffic_level VARCHAR(50),

    weather_condition VARCHAR(50),

    delay_risk VARCHAR(20),

    distance_km DECIMAL(10,2)

);