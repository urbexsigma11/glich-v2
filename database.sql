CREATE DATABASE IF NOT EXISTS black_kat_core;
USE black_kat_core;

CREATE TABLE IF NOT EXISTS cognitive_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_input TEXT,
    logic_eval TEXT,
    memory_eval TEXT,
    final_output TEXT
);

CREATE TABLE IF NOT EXISTS system_evolution_registry (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    admin_action TEXT,
    status VARCHAR(50),
    execution_details TEXT
);

CREATE TABLE IF NOT EXISTS network_nodes (
    node_id INT AUTO_INCREMENT PRIMARY KEY,
    interface_name VARCHAR(100),
    protocol_type VARCHAR(50),
    status VARCHAR(20) DEFAULT 'INACTIVE'
);

INSERT INTO network_nodes (interface_name, protocol_type, status) 
VALUES ('TOR_HIDDEN_GATEWAY', 'SOCKS5/ONION', 'STANDBY');
