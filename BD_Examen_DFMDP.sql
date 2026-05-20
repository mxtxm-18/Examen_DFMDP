create database restaurante_db;
use restaurante_db;

create table platos(
	id int not null auto_increment primary key,
    nombre varchar(100)
);

select * from platos;