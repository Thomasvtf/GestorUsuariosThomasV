-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 26-03-2026 a las 18:18:14
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.1.25

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `empresa`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `departamento`
--

CREATE TABLE `departamento` (
  `idArea` int(11) NOT NULL,
  `nombreArea` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `departamento`
--

INSERT INTO `departamento` (`idArea`, `nombreArea`) VALUES
(1, 'cafeteria'),
(2, 'recursos humanos'),
(3, 'sistemas'),
(4, 'administracion'),
(5, 'contabilidad'),
(6, 'derechos'),
(7, 'coordinacion');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `empleado`
--

CREATE TABLE `empleado` (
  `idEmple` int(11) NOT NULL,
  `docuEmple` varchar(50) NOT NULL,
  `nombreEmple` varchar(50) NOT NULL,
  `apellidoEmple` varchar(50) NOT NULL,
  `cargo` varchar(50) NOT NULL,
  `salarioB` decimal(10,2) NOT NULL,
  `horasExtra` int(11) DEFAULT NULL,
  `boificacion` decimal(10,2) DEFAULT NULL,
  `salud` decimal(10,2) DEFAULT NULL,
  `pension` decimal(10,2) DEFAULT NULL,
  `salarioNeto` decimal(10,2) DEFAULT NULL,
  `idDep` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `empleado`
--

INSERT INTO `empleado` (`idEmple`, `docuEmple`, `nombreEmple`, `apellidoEmple`, `cargo`, `salarioB`, `horasExtra`, `boificacion`, `salud`, `pension`, `salarioNeto`, `idDep`) VALUES
(4, '12', 'Johan', 'Urrego', 'gerente', 5130000.00, 10, 500000.00, 205200.00, 205200.00, 4719600.00, 1),
(5, '13', 'Thomas', 'Vargas', 'empleado', 2615000.00, 5, 100000.00, 104600.00, 104600.00, 2405800.00, 7),
(6, '14', 'Daniela', 'Zambrano', 'gerente', 5115000.00, 5, 100000.00, 204600.00, 204600.00, 4705800.00, 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuario`
--

CREATE TABLE `usuario` (
  `idUsuario` int(11) NOT NULL,
  `usuario` varchar(50) NOT NULL,
  `pasword` varchar(225) NOT NULL,
  `rol` varchar(20) NOT NULL,
  `docuEmple` varchar(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuario`
--

INSERT INTO `usuario` (`idUsuario`, `usuario`, `pasword`, `rol`, `docuEmple`) VALUES
(1, 'Johan12', '12345678', 'empleado', '12'),
(2, 'admin', '123456', 'administrador', NULL),
(3, 'Jesus13', '87654321', 'empleado', '13'),
(4, 'Nally', '654321', 'empleado', '14'),
(7, 'Nally', '654321', 'user', '14');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `departamento`
--
ALTER TABLE `departamento`
  ADD PRIMARY KEY (`idArea`);

--
-- Indices de la tabla `empleado`
--
ALTER TABLE `empleado`
  ADD PRIMARY KEY (`idEmple`),
  ADD UNIQUE KEY `docuEmple` (`docuEmple`),
  ADD KEY `idDep` (`idDep`);

--
-- Indices de la tabla `usuario`
--
ALTER TABLE `usuario`
  ADD PRIMARY KEY (`idUsuario`),
  ADD KEY `docuEmple` (`docuEmple`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `departamento`
--
ALTER TABLE `departamento`
  MODIFY `idArea` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT de la tabla `empleado`
--
ALTER TABLE `empleado`
  MODIFY `idEmple` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT de la tabla `usuario`
--
ALTER TABLE `usuario`
  MODIFY `idUsuario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `empleado`
--
ALTER TABLE `empleado`
  ADD CONSTRAINT `empleado_ibfk_1` FOREIGN KEY (`idDep`) REFERENCES `departamento` (`idArea`);

--
-- Filtros para la tabla `usuario`
--
ALTER TABLE `usuario`
  ADD CONSTRAINT `usuario_ibfk_1` FOREIGN KEY (`docuEmple`) REFERENCES `empleado` (`docuEmple`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
