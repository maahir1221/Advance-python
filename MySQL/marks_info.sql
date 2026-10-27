-- use employees
-- create table marks_info(ID int PRIMARY KEY, Name varchar(50), Marks int)
-- insert into marks_info VALUES (1, 'Maahir', 89)
-- insert into marks_info VALUES (2, 'Kishan', 70)
-- insert into marks_info VALUES (3, 'Shyam', 50)
-- insert into marks_info VALUES (4, 'Arth', 85)
-- insert into marks_info VALUES (5, 'Aditya', 90)
-- insert into marks_info VALUES (6, 'Daksh', 77)
-- select * from marks_info

-- select info.ID , info.Name , info.Age from info LEFT JOIN marks_info ON info.Name= marks_info.Name

 -- CREATE TABLE mb1(p_id int PRIMARY KEY, p_name VARCHAR(50),p_age int)
-- INSERT INTO mb1 VALUE(2,"meshwa",22)

 -- CREATE table rm(r_id int , r_name VARCHAR(50) , p_id int , CONSTRAINT fk_mb1 FOREIGN KEY(p_id) REFERENCES mb1(p_id))
 -- insert into rm (r_id , r_name,p_id) values(12,"mh",2)
--  SELECT * from rm