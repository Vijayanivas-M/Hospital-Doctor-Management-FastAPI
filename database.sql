create database Hospital;

use Hospital;

create table doctors (
    id int primary key AUTO_INCREMENT,
    name varchar(50) not null,
    specialization varchar(40) not null,
    experience int not null,
    consultation_fee float not null,
    email varchar(50) not null,
    availability varchar(20) not null
);

desc doctors;

+------------------+-------------+------+-----+---------+----------------+
| Field            | Type        | Null | Key | Default | Extra          |
+------------------+-------------+------+-----+---------+----------------+
| id               | int         | NO   | PRI | NULL    | auto_increment |
| name             | varchar(50) | NO   |     | NULL    |                |
| specialization   | varchar(40) | NO   |     | NULL    |                |
| experience       | int         | NO   |     | NULL    |                |
| consultation_fee | float         | NO   |     | NULL    |                |
| email            | varchar(50) | NO   |     | NULL    |                |
| availability     | varchar(20) | NO   |     | NULL    |                |
+------------------+-------------+------+-----+---------+----------------+

insert into doctors (name, specialization, experience, consultation_fee, email, availability) VALUES
('Dr. Karthik Subramanian', 'Cardiology', 12, 800, 'karthik.s@apollohealth.in', 'Available'),
('Dr. Meenakshi Sundaram', 'Pediatrics', 8, 500, 'meenakshi.p@citycare.in', 'Available'),
('Dr. Arvind Swaminathan', 'Orthopedics', 15, 900, 'arvind.ortho@medplus.in', 'On Leave'),
('Dr. Priyadharshini R', 'Dermatology', 5, 600, 'priya.derm@skincare.in', 'Available'),
('Dr. Vigneshwaran K', 'Neurology', 10, 1000, 'vignesh.neuro@neurocare.in', 'Busy'),
('Dr. Anitha Rajendran', 'General Medicine', 4, 400, 'anitha.gm@citycare.in', 'Available');

select * from doctors;

+----+-------------------------+------------------+------------+------------------+----------------------------+--------------+
| id | name                    | specialization   | experience | consultation_fee | email                      | availability |
+----+-------------------------+------------------+------------+------------------+----------------------------+--------------+
|  1 | Dr. Karthik Subramanian | Cardiology       |         12 |              800 | karthik.s@apollohealth.in  | Available    |
|  2 | Dr. Meenakshi Sundaram  | Pediatrics       |          8 |              500 | meenakshi.p@citycare.in    | Available    |
|  3 | Dr. Arvind Swaminathan  | Orthopedics      |         15 |              900 | arvind.ortho@medplus.in    | On Leave     |
|  4 | Dr. Priyadharshini R    | Dermatology      |          5 |              600 | priya.derm@skincare.in     | Available    |
|  5 | Dr. Vigneshwaran K      | Neurology        |         10 |             1000 | vignesh.neuro@neurocare.in | Busy         |
|  6 | Dr. Anitha Rajendran    | General Medicine |          4 |              400 | anitha.gm@citycare.in      | Available    |
+----+-------------------------+------------------+------------+------------------+----------------------------+--------------+