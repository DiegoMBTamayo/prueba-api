CREATE DATABASE analitica_api;
USE analitica_api;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(25),
    correo VARCHAR(25),
    fecha_registro DATE
);

INSERT INTO usuarios (nombre, correo, fecha_registro) VALUES
('Elvis Arboleda', 'elvis.a@gmail.com', '2025-10-01'),
('Erick Borja', 'erick.b@gmail.com', '2025-10-02'),
('Lionel Acuña', 'lionel12@hotmail.com', '2025-10-03'),
('Robert Herrera', 'robert04@hotmail.com', '2025-10-04'),
('Diego Tamayo', 'diego.t@gmail.com', '2025-10-05');