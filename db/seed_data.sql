-- แอดมิน 1 คน + นักเรียน 10 คน
INSERT INTO Students (student_id,title,first_name,last_name,dob,school,email,password_hash,is_admin) VALUES
('69000001','Mr','Admin','User','1990-01-01','Demo High','admin@example.com','<HASHED>',1),
('69000002','Mr','Narin','Suksan','2008-05-12','Bangkok High','narin@example.com','<HASHED>',0),
('69000003','Ms','Pim','Sri','2007-11-20','ChiangMai High','pim@example.com','<HASHED>',0),
('69000004','Mr','Ken','Boonsri','2009-02-01','KhonKaen High','ken@example.com','<HASHED>',0),
('69000005','Ms','Mint','Ladda','2007-07-07','Phuket High','mint@example.com','<HASHED>',0),
('69000006','Mr','Beam','Chan','2008-08-18','Udon High','beam@example.com','<HASHED>',0),
('69000007','Ms','Noon','Anan','2006-12-30','Songkhla High','noon@example.com','<HASHED>',0),
('69000008','Mr','Top','Jarun','2009-09-09','Ayutthaya High','top@example.com','<HASHED>',0),
('69000009','Ms','Prae','Chanida','2008-03-03','Lampang High','prae@example.com','<HASHED>',0),
('69000010','Mr','Ball','Chai','2007-01-15','Trang High','ball@example.com','<HASHED>',0),
('69000011','Ms','Jaa','Waree','2009-06-25','Nan High','jaa@example.com','<HASHED>',0);

-- 10 วิชา
INSERT INTO Subjects (subject_code,name,credits,instructor,prereq_code,max_seats,current_enrolled) VALUES
('05500001','Intro to Computing',3,'Dr. A',NULL,50,0),
('05500002','Programming I',3,'Dr. B',NULL,50,0),
('05500003','Programming II',3,'Dr. B','05500002',40,0),   -- prereq: Programming I
('05500004','Discrete Math',3,'Dr. C',NULL,50,0),
('05500005','Data Structures',3,'Dr. D','05500003',35,0),  -- prereq: Programming II
('90690001','Gen Ed: Critical Thinking',2,'Dr. E',NULL,-1,0), -- ไม่จำกัดที่นั่ง
('90690002','Gen Ed: Public Speaking',2,'Dr. F',NULL,200,0),
('05500006','Web Fundamentals',3,'Dr. G',NULL,45,0),
('05500007','Database Systems',3,'Dr. H','05500002',40,0), -- prereq: Programming I
('05500008','Computer Org',3,'Dr. I',NULL,45,0);

-- ลงทะเบียน/เกรดบางวิชา เพื่อให้บางคน “ได้เกรดแล้ว” ผ่าน prereq
-- สมมุติ Narin (69000002) เคยเรียน Programming I และได้ B
INSERT INTO Enrollments (student_id, subject_code, grade)
VALUES ('69000002','05500002','B');
