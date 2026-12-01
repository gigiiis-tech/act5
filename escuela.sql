CREATE DATABASE IF NOT EXISTS escuela DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE escuela;

CREATE TABLE grupo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(10) NOT NULL,
    semestre INT NOT NULL
);

CREATE TABLE alumno (
    id INT AUTO_INCREMENT PRIMARY KEY,
    grupo_id INT NOT NULL,
    matricula VARCHAR(15) NOT NULL UNIQUE,
    nombre VARCHAR(60) NOT NULL,
    apellidos VARCHAR(80) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    FOREIGN KEY (grupo_id) REFERENCES grupo(id) ON DELETE CASCADE
);

CREATE TABLE docente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL
);

CREATE TABLE materia (
    id INT AUTO_INCREMENT PRIMARY KEY,
    docente_id INT NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    FOREIGN KEY (docente_id) REFERENCES docente(id) ON DELETE CASCADE
);

CREATE TABLE inscripcion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    alumno_id INT NOT NULL,
    materia_id INT NOT NULL,
    FOREIGN KEY (alumno_id) REFERENCES alumno(id) ON DELETE CASCADE,
    FOREIGN KEY (materia_id) REFERENCES materia(id) ON DELETE CASCADE
);

CREATE TABLE calificacion (
    id INT AUTO_INCREMENT PRIMARY KEY,
    inscripcion_id INT NOT NULL,
    parcial INT NOT NULL,
    valor DECIMAL(4,2) NOT NULL,
    FOREIGN KEY (inscripcion_id) REFERENCES inscripcion(id) ON DELETE CASCADE
);