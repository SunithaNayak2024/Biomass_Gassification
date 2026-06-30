
CREATE DATABASE gasification_db;

USE gasification_db;

CREATE TABLE reactor_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    temperature_C INT,
    pressure_bar FLOAT,
    biomass_feed_rate_kg_hr FLOAT,
    hydrogen_percent FLOAT,
    carbon_monoxide_percent FLOAT,
    efficiency_percent FLOAT
);
