CREATE TABLE `barbearia`.`cliente` (
`id_cliente` int(11) NOT NULL AUTO_INCREMENT,
  `nomecomp_cliente` varchar(100) NOT NULL DEFAULT '0',
  `cpf_cliente` varchar(20) NOT NULL,
  `telefone_cliente` varchar(20) NOT NULL DEFAULT '0',
  `email_cliente` varchar(200) NOT NULL DEFAULT '0',
PRIMARY KEY(`id_cliente`)
);
CREATE TABLE `barbearia`.`agendamentos` (
`id_cli_agn` int(11) NOT NULL AUTO_INCREMENT,
  `nome_cli_agn` varchar(100) NOT NULL DEFAULT '0',
  `cpf_cli_agn` varchar(20) NOT NULL,
  `telefone_cli_agn` varchar(20) NOT NULL DEFAULT '0',
  `data_cli_agn` varchar(20) NOT NULL DEFAULT '0',
    `hora_cli_agn` varchar(20) NOT NULL DEFAULT '0',
PRIMARY KEY(`id_cli_agn`)
);
