/*
SQLyog Community Edition- MySQL GUI v7.01 
MySQL - 5.0.27-community-nt : Database - ai_exam_system
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;

CREATE DATABASE /*!32312 IF NOT EXISTS*/`ai_exam_system` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `ai_exam_system`;

/*Table structure for table `activity_logs` */

DROP TABLE IF EXISTS `activity_logs`;

CREATE TABLE `activity_logs` (
  `id` int(11) NOT NULL auto_increment,
  `user_id` int(11) default NULL,
  `action` varchar(100) NOT NULL,
  `entity_type` varchar(50) default NULL,
  `entity_id` int(11) default NULL,
  `description` text,
  `ip_address` varchar(45) default NULL,
  `user_agent` varchar(500) default NULL,
  `status` enum('success','failure','warning') NOT NULL,
  `created_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  KEY `ix_activity_logs_user_id` (`user_id`),
  KEY `ix_activity_logs_created_at` (`created_at`),
  KEY `ix_activity_logs_id` (`id`),
  KEY `ix_activity_logs_action` (`action`),
  CONSTRAINT `activity_logs_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `activity_logs` */

insert  into `activity_logs`(`id`,`user_id`,`action`,`entity_type`,`entity_id`,`description`,`ip_address`,`user_agent`,`status`,`created_at`) values (1,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:07:39'),(2,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:15:22'),(3,2,'user_registered','user',2,'New UserRole.student registered: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:20:25'),(4,3,'user_registered','user',3,'New UserRole.teacher registered: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:21:12'),(5,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:23:59'),(6,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:24:47'),(7,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:27:40'),(8,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:27:54'),(9,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:28:36'),(10,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:48:53'),(11,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-03 19:50:59'),(12,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 16:20:38'),(13,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 16:21:46'),(14,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:08:52'),(15,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:10:41'),(16,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:11:36'),(17,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:12:51'),(18,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:15:05'),(19,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:26:43'),(20,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:27:17'),(21,NULL,'login_failed','user',NULL,'Failed login for email: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','failure','2026-06-04 18:39:50'),(22,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:39:57'),(23,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:45:11'),(24,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-04 18:46:47'),(25,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-05 17:53:38'),(26,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-05 17:54:33'),(27,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-05 17:59:48'),(28,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-05 18:04:17'),(29,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 18:29:12'),(30,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 18:35:55'),(31,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 18:41:49'),(32,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 18:47:16'),(33,NULL,'login_failed','user',NULL,'Failed login for email: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','failure','2026-06-06 18:48:11'),(34,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 18:48:19'),(35,NULL,'login_failed','user',NULL,'Failed login for email: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','failure','2026-06-06 18:51:51'),(36,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 18:51:59'),(37,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 18:56:32'),(38,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 18:57:06'),(39,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 18:58:37'),(40,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 19:36:59'),(41,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 19:37:47'),(42,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 19:38:10'),(43,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 19:43:21'),(44,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 19:46:20'),(45,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 19:54:47'),(46,1,'login_success','user',1,'User logged in: admin@examportal.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 19:57:02'),(47,3,'login_success','user',3,'User logged in: roshan@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 19:57:57'),(48,2,'login_success','user',2,'User logged in: amit@gmail.com','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36','success','2026-06-06 19:58:43');

/*Table structure for table `answers` */

DROP TABLE IF EXISTS `answers`;

CREATE TABLE `answers` (
  `id` int(11) NOT NULL auto_increment,
  `attempt_id` int(11) NOT NULL,
  `question_id` int(11) NOT NULL,
  `selected_option` enum('A','B','C','D') default NULL,
  `answer_text` text,
  `marks_awarded` decimal(5,2) default NULL,
  `is_correct` tinyint(1) default NULL,
  `ai_score` decimal(5,2) default NULL,
  `ai_explanation` text,
  `ai_feedback` text,
  `answered_at` datetime NOT NULL,
  `last_updated` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `uq_answer` (`attempt_id`,`question_id`),
  KEY `ix_answers_question_id` (`question_id`),
  KEY `ix_answers_attempt_id` (`attempt_id`),
  KEY `ix_answers_id` (`id`),
  CONSTRAINT `answers_ibfk_1` FOREIGN KEY (`attempt_id`) REFERENCES `attempts` (`id`) ON DELETE CASCADE,
  CONSTRAINT `answers_ibfk_2` FOREIGN KEY (`question_id`) REFERENCES `question_bank` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `answers` */

insert  into `answers`(`id`,`attempt_id`,`question_id`,`selected_option`,`answer_text`,`marks_awarded`,`is_correct`,`ai_score`,`ai_explanation`,`ai_feedback`,`answered_at`,`last_updated`) values (16,4,68,'D',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 18:59:40','2026-06-06 19:20:46'),(17,4,66,'D',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 19:20:36','2026-06-06 19:20:46'),(18,4,69,'B',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 19:20:38','2026-06-06 19:20:46'),(19,4,67,'C',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 19:20:40','2026-06-06 19:20:46'),(20,4,70,'B',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 19:20:43','2026-06-06 19:20:46'),(21,5,78,'D',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 19:46:47','2026-06-06 19:47:34'),(22,5,77,'A',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 19:46:51','2026-06-06 19:47:34'),(23,5,76,'A',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 19:47:22','2026-06-06 19:47:34'),(24,5,80,'D',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 19:47:24','2026-06-06 19:47:34'),(25,5,79,'A',NULL,'0.00',0,NULL,NULL,NULL,'2026-06-06 19:47:27','2026-06-06 19:47:34');

/*Table structure for table `attempts` */

DROP TABLE IF EXISTS `attempts`;

CREATE TABLE `attempts` (
  `id` int(11) NOT NULL auto_increment,
  `exam_id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `started_at` datetime NOT NULL,
  `submitted_at` datetime default NULL,
  `time_taken_seconds` int(11) default NULL,
  `status` enum('in_progress','submitted','auto_submitted','terminated') NOT NULL,
  `tab_switch_count` int(11) NOT NULL,
  `fullscreen_exits` int(11) NOT NULL,
  `suspicious_activity` tinyint(1) NOT NULL,
  `total_marks` decimal(7,2) default NULL,
  `obtained_marks` decimal(7,2) default NULL,
  `percentage` decimal(5,2) default NULL,
  `is_passed` tinyint(1) default NULL,
  `ai_evaluated` tinyint(1) NOT NULL,
  `evaluation_completed_at` datetime default NULL,
  `created_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `uq_attempt` (`exam_id`,`student_id`),
  KEY `ix_attempts_id` (`id`),
  KEY `ix_attempts_status` (`status`),
  KEY `ix_attempts_student_id` (`student_id`),
  KEY `ix_attempts_exam_id` (`exam_id`),
  CONSTRAINT `attempts_ibfk_1` FOREIGN KEY (`exam_id`) REFERENCES `exams` (`id`),
  CONSTRAINT `attempts_ibfk_2` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `attempts` */

insert  into `attempts`(`id`,`exam_id`,`student_id`,`started_at`,`submitted_at`,`time_taken_seconds`,`status`,`tab_switch_count`,`fullscreen_exits`,`suspicious_activity`,`total_marks`,`obtained_marks`,`percentage`,`is_passed`,`ai_evaluated`,`evaluation_completed_at`,`created_at`) values (4,11,2,'2026-06-06 18:59:29','2026-06-06 19:20:46',1277,'submitted',0,0,0,'100.00','0.00','0.00',0,0,NULL,'2026-06-06 18:59:29'),(5,14,2,'2026-06-06 19:46:38','2026-06-06 19:47:34',56,'submitted',0,0,0,'100.00','0.00','0.00',0,0,NULL,'2026-06-06 19:46:38');

/*Table structure for table `courses` */

DROP TABLE IF EXISTS `courses`;

CREATE TABLE `courses` (
  `id` int(11) NOT NULL auto_increment,
  `name` varchar(200) NOT NULL,
  `code` varchar(20) NOT NULL,
  `description` text,
  `duration_years` int(11) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_by` int(11) NOT NULL,
  `created_at` datetime NOT NULL,
  `updated_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `ix_courses_code` (`code`),
  KEY `created_by` (`created_by`),
  KEY `ix_courses_id` (`id`),
  CONSTRAINT `courses_ibfk_1` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `courses` */

insert  into `courses`(`id`,`name`,`code`,`description`,`duration_years`,`is_active`,`created_by`,`created_at`,`updated_at`) values (1,'deep learning','MCA','learning ai',1,1,1,'2026-06-03 19:22:17','2026-06-03 19:22:17');

/*Table structure for table `exam_enrollments` */

DROP TABLE IF EXISTS `exam_enrollments`;

CREATE TABLE `exam_enrollments` (
  `id` int(11) NOT NULL auto_increment,
  `exam_id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `enrolled_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `uq_enrollment` (`exam_id`,`student_id`),
  KEY `student_id` (`student_id`),
  KEY `ix_exam_enrollments_id` (`id`),
  CONSTRAINT `exam_enrollments_ibfk_1` FOREIGN KEY (`exam_id`) REFERENCES `exams` (`id`) ON DELETE CASCADE,
  CONSTRAINT `exam_enrollments_ibfk_2` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `exam_enrollments` */

insert  into `exam_enrollments`(`id`,`exam_id`,`student_id`,`enrolled_at`) values (6,11,2,'2026-06-06 18:58:43'),(7,14,2,'2026-06-06 19:46:33');

/*Table structure for table `exam_questions` */

DROP TABLE IF EXISTS `exam_questions`;

CREATE TABLE `exam_questions` (
  `id` int(11) NOT NULL auto_increment,
  `exam_id` int(11) NOT NULL,
  `question_id` int(11) NOT NULL,
  `order_number` int(11) NOT NULL,
  `marks` decimal(5,2) NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `uq_exam_question` (`exam_id`,`question_id`),
  KEY `question_id` (`question_id`),
  KEY `ix_exam_questions_exam_id` (`exam_id`),
  KEY `ix_exam_questions_id` (`id`),
  CONSTRAINT `exam_questions_ibfk_1` FOREIGN KEY (`exam_id`) REFERENCES `exams` (`id`) ON DELETE CASCADE,
  CONSTRAINT `exam_questions_ibfk_2` FOREIGN KEY (`question_id`) REFERENCES `question_bank` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `exam_questions` */

insert  into `exam_questions`(`id`,`exam_id`,`question_id`,`order_number`,`marks`) values (31,11,66,1,'10.00'),(32,11,67,2,'10.00'),(33,11,68,3,'10.00'),(34,11,69,4,'10.00'),(35,11,70,5,'10.00'),(41,14,76,1,'1.00'),(42,14,77,2,'1.00'),(43,14,78,3,'1.00'),(44,14,79,4,'1.00'),(45,14,80,5,'1.00');

/*Table structure for table `exams` */

DROP TABLE IF EXISTS `exams`;

CREATE TABLE `exams` (
  `id` int(11) NOT NULL auto_increment,
  `title` varchar(300) NOT NULL,
  `description` text,
  `subject_id` int(11) NOT NULL,
  `created_by` int(11) NOT NULL,
  `start_datetime` datetime NOT NULL,
  `end_datetime` datetime NOT NULL,
  `duration_minutes` int(11) NOT NULL,
  `total_marks` decimal(7,2) NOT NULL,
  `passing_marks` decimal(7,2) NOT NULL,
  `total_questions` int(11) NOT NULL,
  `mcq_count` int(11) NOT NULL,
  `subjective_count` int(11) NOT NULL,
  `negative_marking` tinyint(1) NOT NULL,
  `negative_marks_per_q` decimal(4,2) NOT NULL,
  `shuffle_questions` tinyint(1) NOT NULL,
  `shuffle_options` tinyint(1) NOT NULL,
  `allow_review` tinyint(1) NOT NULL,
  `tab_switch_limit` int(11) NOT NULL,
  `fullscreen_required` tinyint(1) NOT NULL,
  `webcam_required` tinyint(1) NOT NULL,
  `status` enum('draft','published','active','completed','cancelled') NOT NULL,
  `instructions` text,
  `created_at` datetime NOT NULL,
  `updated_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  KEY `created_by` (`created_by`),
  KEY `ix_exams_status` (`status`),
  KEY `ix_exams_subject_id` (`subject_id`),
  KEY `ix_exams_id` (`id`),
  CONSTRAINT `exams_ibfk_1` FOREIGN KEY (`subject_id`) REFERENCES `subjects` (`id`),
  CONSTRAINT `exams_ibfk_2` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `exams` */

insert  into `exams`(`id`,`title`,`description`,`subject_id`,`created_by`,`start_datetime`,`end_datetime`,`duration_minutes`,`total_marks`,`passing_marks`,`total_questions`,`mcq_count`,`subjective_count`,`negative_marking`,`negative_marks_per_q`,`shuffle_questions`,`shuffle_options`,`allow_review`,`tab_switch_limit`,`fullscreen_required`,`webcam_required`,`status`,`instructions`,`created_at`,`updated_at`) values (11,'MID TERM EXAM',NULL,1,3,'2026-06-07 00:29:00','2026-06-07 03:00:00',60,'100.00','40.00',5,5,0,0,'0.25',1,1,1,3,1,0,'active',NULL,'2026-06-06 18:58:00','2026-06-06 18:59:29'),(14,'final exam',NULL,1,3,'2026-06-07 01:16:00','2026-06-07 04:00:00',60,'100.00','40.00',5,5,0,0,'0.25',1,1,1,3,1,0,'active',NULL,'2026-06-06 19:45:24','2026-06-06 19:46:38');

/*Table structure for table `feedback_reports` */

DROP TABLE IF EXISTS `feedback_reports`;

CREATE TABLE `feedback_reports` (
  `id` int(11) NOT NULL auto_increment,
  `result_id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `exam_id` int(11) NOT NULL,
  `overall_feedback` text,
  `strengths` text,
  `weak_areas` text,
  `recommendations` text,
  `topic_wise_analysis` text,
  `study_plan` text,
  `model_used` varchar(100) default NULL,
  `generated_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `result_id` (`result_id`),
  KEY `ix_feedback_reports_student_id` (`student_id`),
  KEY `ix_feedback_reports_exam_id` (`exam_id`),
  KEY `ix_feedback_reports_id` (`id`),
  CONSTRAINT `feedback_reports_ibfk_1` FOREIGN KEY (`result_id`) REFERENCES `results` (`id`) ON DELETE CASCADE,
  CONSTRAINT `feedback_reports_ibfk_2` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `feedback_reports_ibfk_3` FOREIGN KEY (`exam_id`) REFERENCES `exams` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `feedback_reports` */

insert  into `feedback_reports`(`id`,`result_id`,`student_id`,`exam_id`,`overall_feedback`,`strengths`,`weak_areas`,`recommendations`,`topic_wise_analysis`,`study_plan`,`model_used`,`generated_at`) values (3,4,2,11,'Amit, I want to start by acknowledging that receiving a score of 0.0% on the MID TERM EXAM in Science can be disappointing. However, it\'s essential to remember that this is a stepping stone for growth and improvement. It takes courage to face challenges, and I commend you for taking the exam. Your performance indicates that there are areas where you need to focus and work on. Let\'s break it down and create a plan to help you improve. It\'s crucial to understand that everyone faces setbacks, but it\'s how we respond that matters. We\'ll work together to identify your strengths and weaknesses, and develop strategies to enhance your understanding of Science. With dedication and the right approach, you can make significant progress and achieve your goals.','[\"Your willingness to take the exam despite potential challenges shows resilience\", \"You attempted all questions, indicating a readiness to engage with the material\", \"Your participation in the exam demonstrates a level of commitment to your academic journey\"]','[\"Understanding and applying scientific concepts, as evidenced by incorrect answers\", \"Lack of grasp on fundamental principles of Science, leading to incorrect responses\"]','[\"Regularly review and practice with past exam papers or sample questions to get familiar with the exam format and content\", \"Focus on building a strong foundation in the basic principles of Science, and then progress to more complex topics\", \"Seek additional support from your teacher, tutor, or classmates to clarify any doubts or difficulties you\'re facing\", \"Develop a consistent study routine, allocating specific times for studying, practicing, and reviewing Science\"]','{\"General Science\": \"Since specific topic details are not provided, it\'s essential to review the entire Science syllabus to identify areas where you need improvement\", \"Scientific Concepts\": \"Focus on understanding and applying these concepts to improve your overall performance\"}','For the next two weeks, dedicate 30 minutes each day to reviewing your Science notes and textbook. Allocate 1 hour on the weekends to practice with sample questions or past exams. Each week, focus on a different topic or area where you struggled, and seek help when needed. By the end of two weeks, aim to have covered at least 50% of the Science syllabus and practiced a significant number of questions.','groq/llama-3.3-70b-versatile','2026-06-06 19:21:03');

/*Table structure for table `notifications` */

DROP TABLE IF EXISTS `notifications`;

CREATE TABLE `notifications` (
  `id` int(11) NOT NULL auto_increment,
  `user_id` int(11) NOT NULL,
  `title` varchar(300) NOT NULL,
  `message` text NOT NULL,
  `type` enum('info','success','warning','error','exam') NOT NULL,
  `is_read` tinyint(1) NOT NULL,
  `link` varchar(500) default NULL,
  `created_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  KEY `ix_notifications_user_id` (`user_id`),
  KEY `ix_notifications_is_read` (`is_read`),
  KEY `ix_notifications_id` (`id`),
  CONSTRAINT `notifications_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `notifications` */

/*Table structure for table `question_bank` */

DROP TABLE IF EXISTS `question_bank`;

CREATE TABLE `question_bank` (
  `id` int(11) NOT NULL auto_increment,
  `subject_id` int(11) NOT NULL,
  `created_by` int(11) NOT NULL,
  `question_text` text NOT NULL,
  `question_type` enum('mcq','subjective','true_false') NOT NULL,
  `difficulty` enum('easy','medium','hard') NOT NULL,
  `marks` decimal(5,2) NOT NULL,
  `option_a` text,
  `option_b` text,
  `option_c` text,
  `option_d` text,
  `correct_option` enum('A','B','C','D') default NULL,
  `model_answer` text,
  `keywords` text,
  `topic` varchar(200) default NULL,
  `is_ai_generated` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime NOT NULL,
  `updated_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  KEY `created_by` (`created_by`),
  KEY `ix_question_bank_id` (`id`),
  KEY `ix_question_bank_question_type` (`question_type`),
  KEY `ix_question_bank_difficulty` (`difficulty`),
  KEY `ix_question_bank_subject_id` (`subject_id`),
  CONSTRAINT `question_bank_ibfk_1` FOREIGN KEY (`subject_id`) REFERENCES `subjects` (`id`) ON DELETE CASCADE,
  CONSTRAINT `question_bank_ibfk_2` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `question_bank` */

insert  into `question_bank`(`id`,`subject_id`,`created_by`,`question_text`,`question_type`,`difficulty`,`marks`,`option_a`,`option_b`,`option_c`,`option_d`,`correct_option`,`model_answer`,`keywords`,`topic`,`is_ai_generated`,`is_active`,`created_at`,`updated_at`) values (1,1,3,'What is the primary function of the activation function in a deep neural network?','mcq','medium','1.00','To reduce the dimensionality of the input data','To introduce non-linearity into the model, enabling it to learn complex relationships','To increase the number of parameters in the model','To simplify the optimization process','B',NULL,NULL,'Deep Learning Basics',1,0,'2026-06-03 19:25:19','2026-06-03 19:32:27'),(2,1,3,'Which of the following deep learning architectures is particularly well-suited for sequence-to-sequence tasks, such as machine translation?','mcq','medium','1.00','Convolutional Neural Network (CNN)','Recurrent Neural Network (RNN)','Transformers','Autoencoders','C',NULL,NULL,'Deep Learning Architectures',1,0,'2026-06-03 19:25:19','2026-06-03 19:32:31'),(3,1,3,'What is the purpose of batch normalization in deep neural networks?','mcq','medium','1.00','To reduce overfitting by adding noise to the input data','To accelerate the training process by parallelizing computations','To normalize the activations of each layer, reducing internal covariate shift','To improve the interpretability of the model by visualizing feature maps','C',NULL,NULL,'Deep Learning Techniques',1,0,'2026-06-03 19:25:19','2026-06-03 19:32:34'),(4,1,3,'Which of the following optimization algorithms is commonly used in deep learning to adapt the learning rate for each parameter individually?','mcq','medium','1.00','Stochastic Gradient Descent (SGD)','Adam','RMSProp','Momentum','B',NULL,NULL,'Deep Learning Optimization',1,0,'2026-06-03 19:25:19','2026-06-03 19:32:37'),(5,1,3,'What is the primary challenge in training deep neural networks, particularly those with many layers?','mcq','medium','1.00','Overfitting due to the large number of parameters','Underfitting due to the limited capacity of the model','Vanishing gradients, which hinder the propagation of error signals','Exploding gradients, which cause the model to diverge during training','C',NULL,NULL,'Deep Learning Challenges',1,0,'2026-06-03 19:25:19','2026-06-03 19:32:40'),(6,1,3,'What is the primary function of the activation function in a deep learning neural network?','mcq','medium','1.00','To normalize the input data','To introduce non-linearity into the model','To optimize the model\'s parameters','To regularize the model\'s output','B',NULL,NULL,'Deep Learning Basics',1,0,'2026-06-03 19:33:19','2026-06-03 19:37:51'),(7,1,3,'Which deep learning architecture is particularly well-suited for image classification tasks?','mcq','medium','1.00','Recurrent Neural Network (RNN)','Convolutional Neural Network (CNN)','Autoencoder','Generative Adversarial Network (GAN)','B',NULL,NULL,'Deep Learning Architectures',1,0,'2026-06-03 19:33:19','2026-06-03 19:37:54'),(8,1,3,'What is the purpose of the backpropagation algorithm in deep learning?','mcq','medium','1.00','To update the model\'s parameters during training','To initialize the model\'s weights','To preprocess the input data','To evaluate the model\'s performance','A',NULL,NULL,'Deep Learning Training',1,0,'2026-06-03 19:33:19','2026-06-03 19:37:57'),(9,1,3,'Which regularization technique is commonly used to prevent overfitting in deep learning models?','mcq','medium','1.00','Dropout','Batch normalization','Data augmentation','Early stopping','A',NULL,NULL,'Deep Learning Regularization',1,0,'2026-06-03 19:33:19','2026-06-03 19:38:00'),(10,1,3,'What is the primary advantage of using transfer learning in deep learning?','mcq','medium','1.00','Reducing the risk of overfitting','Improving the model\'s interpretability','Speeding up the training process','Allowing the model to learn from scratch','C',NULL,NULL,'Deep Learning Applications',1,0,'2026-06-03 19:33:19','2026-06-03 19:38:02'),(11,1,3,'What is the primary reason for using deep learning models in image classification tasks?','mcq','medium','1.00','To reduce the need for feature engineering','To improve the interpretability of model results','To decrease the computational resources required','To increase the model\'s sensitivity to outliers','A',NULL,NULL,'Deep Learning Applications',1,0,'2026-06-03 19:40:03','2026-06-03 19:55:07'),(12,1,3,'Which of the following deep learning architectures is most suitable for sequential data, such as time series forecasting or natural language processing?','mcq','medium','1.00','Convolutional Neural Networks (CNNs)','Recurrent Neural Networks (RNNs)','Autoencoders','Generative Adversarial Networks (GANs)','B',NULL,NULL,'Deep Learning Architectures',1,0,'2026-06-03 19:40:03','2026-06-03 19:55:13'),(13,1,3,'What is the purpose of the activation function in a deep neural network?','mcq','medium','1.00','To introduce linearity into the model','To reduce the dimensionality of the input data','To increase the sparsity of the model\'s parameters','To introduce non-linearity into the model','D',NULL,NULL,'Deep Learning Fundamentals',1,0,'2026-06-03 19:40:03','2026-06-03 19:55:11'),(14,1,3,'Which of the following techniques is commonly used to prevent overfitting in deep learning models?','mcq','medium','1.00','Data augmentation','Early stopping','Batch normalization','All of the above are used, but dropout is also a popular choice','A',NULL,NULL,'Deep Learning Regularization',1,0,'2026-06-03 19:40:03','2026-06-03 19:55:16'),(15,1,3,'What is the primary advantage of using transfer learning in deep learning models?','mcq','medium','1.00','Reduced risk of overfitting','Improved model interpretability','Faster training times and improved performance on small datasets','Increased model complexity','C',NULL,NULL,'Deep Learning Applications',1,0,'2026-06-03 19:40:03','2026-06-03 19:55:19'),(16,1,3,'What is the primary advantage of using deep learning models in image recognition tasks?','mcq','medium','1.00','Improved accuracy due to the use of hand-engineered features','Ability to learn complex patterns and features from raw data','Reduced computational requirements compared to traditional machine learning models','Simplified model interpretability due to the use of fewer parameters','B',NULL,NULL,'Introduction to Deep Learning',1,0,'2026-06-03 19:51:26','2026-06-03 19:54:50'),(17,1,3,'Which of the following deep learning architectures is particularly well-suited for modeling sequential data, such as time series or natural language?','mcq','medium','1.00','Convolutional Neural Networks (CNNs)','Recurrent Neural Networks (RNNs)','Autoencoders','Generative Adversarial Networks (GANs)','B',NULL,NULL,'Deep Learning Architectures',1,0,'2026-06-03 19:51:26','2026-06-03 19:54:55'),(18,1,3,'What is the purpose of the activation function in a deep neural network?','mcq','medium','1.00','To reduce the dimensionality of the input data','To introduce non-linearity into the model, enabling it to learn more complex relationships','To increase the computational efficiency of the model','To improve the interpretability of the model\'s outputs','B',NULL,NULL,'Deep Neural Network Components',1,0,'2026-06-03 19:51:26','2026-06-03 19:54:58'),(19,1,3,'Which of the following techniques is commonly used to prevent overfitting in deep learning models?','mcq','medium','1.00','Data augmentation','Early stopping','Batch normalization','All of the above are commonly used, but the best choice is DropOut','A',NULL,NULL,'Deep Learning Training Techniques',1,0,'2026-06-03 19:51:26','2026-06-03 19:55:01'),(20,1,3,'What is the primary difference between a generative model and a discriminative model in deep learning?','mcq','medium','1.00','The type of activation function used in the output layer','The direction of the inference, with generative models inferring the input from the output and discriminative models inferring the output from the input','The number of hidden layers used in the model','The optimization algorithm used to train the model','B',NULL,NULL,'Deep Learning Model Types',1,0,'2026-06-03 19:51:26','2026-06-03 19:55:04'),(21,1,3,'What is the primary advantage of using deep learning models in image recognition tasks?','mcq','medium','1.00','Improved dataset size handling','Enhanced feature extraction and representation','Faster model training times','Simplified model interpretability','B',NULL,NULL,'Deep Learning Applications',1,0,'2026-06-03 19:55:36','2026-06-03 20:07:36'),(22,1,3,'Which of the following deep learning architectures is well-suited for sequential data such as time series forecasting or natural language processing?','mcq','medium','1.00','Convolutional Neural Networks (CNNs)','Recurrent Neural Networks (RNNs)','Autoencoders','Transformers','B',NULL,NULL,'Deep Learning Architectures',1,0,'2026-06-03 19:55:36','2026-06-03 20:07:38'),(23,1,3,'What is the purpose of the activation function in a deep neural network?','mcq','medium','1.00','To reduce the dimensionality of the input data','To introduce non-linearity into the model, enabling it to learn complex relationships','To increase the risk of overfitting by adding more parameters','To speed up the training process by simplifying the loss function','B',NULL,NULL,'Deep Learning Fundamentals',1,0,'2026-06-03 19:55:36','2026-06-03 20:07:41'),(24,1,3,'Which deep learning technique is used to prevent overfitting by adding noise to the input data during training?','mcq','medium','1.00','Dropout','Batch Normalization','Data Augmentation','Early Stopping','C',NULL,NULL,'Deep Learning Regularization Techniques',1,0,'2026-06-03 19:55:36','2026-06-03 20:07:44'),(25,1,3,'What is the role of the optimizer in deep learning?','mcq','medium','1.00','To initialize the model\'s weights and biases','To regularize the model and prevent overfitting','To update the model\'s parameters based on the loss function and gradients','To evaluate the model\'s performance on a test dataset','C',NULL,NULL,'Deep Learning Training',1,0,'2026-06-03 19:55:36','2026-06-03 20:07:47'),(26,1,3,'What is the primary advantage of using deep learning models over traditional machine learning models in image classification tasks?','mcq','medium','1.00','Improved interpretability of results','Ability to learn complex patterns and features from large datasets','Reduced computational requirements','Simplified model training and deployment','B',NULL,NULL,'Introduction to Deep Learning',1,0,'2026-06-03 20:08:19','2026-06-04 16:23:35'),(27,1,3,'Which of the following deep learning architectures is most suitable for natural language processing tasks, such as language translation and text summarization?','mcq','medium','1.00','Convolutional Neural Networks (CNNs)','Recurrent Neural Networks (RNNs)','Autoencoders','Generative Adversarial Networks (GANs)','B',NULL,NULL,'Deep Learning Architectures',1,0,'2026-06-03 20:08:19','2026-06-06 18:54:26'),(28,1,3,'What is the purpose of the activation function in a deep learning model, such as a neural network?','mcq','medium','1.00','To reduce the dimensionality of the input data','To introduce non-linearity into the model, allowing it to learn complex relationships','To increase the computational efficiency of the model','To improve the interpretability of the model\'s results','B',NULL,NULL,'Deep Learning Fundamentals',1,0,'2026-06-03 20:08:19','2026-06-06 18:54:26'),(29,1,3,'Which of the following techniques is commonly used to prevent overfitting in deep learning models?','mcq','medium','1.00','Data augmentation','Early stopping','Dropout regularization','All of the above are not correct, but batch normalization is','C',NULL,NULL,'Deep Learning Best Practices',1,0,'2026-06-03 20:08:19','2026-06-06 18:54:26'),(30,1,3,'What is the primary difference between a generative model and a discriminative model in deep learning?','mcq','medium','1.00','Generative models are used for supervised learning, while discriminative models are used for unsupervised learning','Generative models learn to generate new data samples, while discriminative models learn to predict a target output','Generative models are used for regression tasks, while discriminative models are used for classification tasks','Generative models are used for image classification, while discriminative models are used for natural language processing','B',NULL,NULL,'Deep Learning Applications',1,0,'2026-06-03 20:08:19','2026-06-04 16:23:39'),(31,1,3,'What is the primary goal of Artificial Intelligence as a field of science?','mcq','medium','1.00','To create machines that can perform tasks that typically require human intelligence','To develop algorithms for solving complex mathematical problems','To design and manufacture robots for industrial automation','To improve the efficiency of computer networks and databases','A',NULL,NULL,'Introduction to AI',1,0,'2026-06-04 16:40:06','2026-06-06 18:54:26'),(32,1,3,'Which of the following AI techniques is inspired by the structure and function of the human brain?','mcq','medium','1.00','Decision Trees','Neural Networks','Evolutionary Algorithms','Rule-Based Systems','B',NULL,NULL,'AI Techniques',1,0,'2026-06-04 16:40:06','2026-06-06 18:54:26'),(33,1,3,'What is the term for the ability of an AI system to learn from data and improve its performance over time?','mcq','medium','1.00','Machine Learning','Natural Language Processing','Computer Vision','Robotics','A',NULL,NULL,'Machine Learning',1,0,'2026-06-04 16:40:06','2026-06-06 18:54:26'),(34,1,3,'Which of the following applications of AI is focused on enabling machines to understand and generate human language?','mcq','medium','1.00','Image Recognition','Speech Recognition','Natural Language Processing','Expert Systems','C',NULL,NULL,'NLP and Robotics',1,0,'2026-06-04 16:40:06','2026-06-06 18:54:26'),(35,1,3,'What is the term for the integration of AI systems with other technologies, such as sensors and actuators, to create intelligent systems that can interact with the physical world?','mcq','medium','1.00','Human-Computer Interaction','Robotics and Autonomous Systems','Internet of Things','Cyber-Physical Systems','D',NULL,NULL,'AI Applications',1,0,'2026-06-04 16:40:06','2026-06-06 18:54:26'),(36,1,3,'What is the primary goal of Machine Learning (ML) in data analysis?','mcq','medium','1.00','To visualize complex data','To identify patterns and make predictions','To optimize database queries','To develop software applications','B',NULL,NULL,'Introduction to ML',1,0,'2026-06-04 17:20:39','2026-06-06 18:54:26'),(37,1,3,'Which of the following ML algorithms is commonly used for classification problems?','mcq','medium','1.00','Linear Regression','Decision Trees','Clustering','Principal Component Analysis','B',NULL,NULL,'ML Algorithms',1,0,'2026-06-04 17:20:39','2026-06-06 18:54:26'),(38,1,3,'What is the key difference between supervised and unsupervised ML approaches?','mcq','medium','1.00','The type of data used for training','The presence or absence of labeled data','The complexity of the algorithm','The computational resources required','B',NULL,NULL,'ML Paradigms',1,0,'2026-06-04 17:20:39','2026-06-06 18:54:26'),(39,1,3,'How does overfitting occur in ML models?','mcq','medium','1.00','When a model is too simple and fails to capture important patterns','When a model is too complex and fits the noise in the training data','When a model is trained on a small dataset','When a model is evaluated on a test dataset','B',NULL,NULL,'ML Challenges',1,0,'2026-06-04 17:20:39','2026-06-06 18:54:26'),(40,1,3,'What is the purpose of cross-validation in ML model evaluation?','mcq','medium','1.00','To compare the performance of different algorithms','To evaluate the performance of a model on unseen data','To select the optimal hyperparameters for a model','To reduce the computational cost of training','B',NULL,NULL,'ML Evaluation',1,0,'2026-06-04 17:20:39','2026-06-06 18:54:26'),(41,1,3,'What does DSA typically stand for in the context of science and technology?','mcq','medium','1.00','Digital Signal Analysis','Data Structure Algorithm','Data Science Application','Digital System Architecture','B',NULL,NULL,'Introduction to DSA',1,0,'2026-06-04 18:13:51','2026-06-06 18:54:26'),(42,1,3,'Which of the following is a key aspect of DSA in computer science?','mcq','medium','1.00','Machine learning models','Database management systems','Efficient use of data structures and algorithms','Computer networking protocols','C',NULL,NULL,'Key aspects of DSA',1,0,'2026-06-04 18:13:51','2026-06-06 18:54:26'),(43,1,3,'What is the primary goal of analyzing DSA in computer science?','mcq','medium','1.00','To improve software development life cycles','To enhance computer network security','To optimize the performance of algorithms and data structures','To develop new programming languages','C',NULL,NULL,'Goals of DSA analysis',1,0,'2026-06-04 18:13:51','2026-06-06 18:54:26'),(44,1,3,'Which data structure is commonly used in DSA to implement recursive algorithms?','mcq','medium','1.00','Stack','Queue','Tree','Graph','A',NULL,NULL,'DSA data structures',1,0,'2026-06-04 18:13:51','2026-06-06 18:54:26'),(45,1,3,'What is the time complexity of a DSA algorithm that uses a binary search approach?','mcq','medium','1.00','O(n)','O(n log n)','O(log n)','O(n^2)','C',NULL,NULL,'DSA algorithm complexity',1,0,'2026-06-04 18:13:51','2026-06-06 18:54:26'),(46,1,3,'What does the K in KNN stand for in the context of machine learning?','mcq','medium','13.50','Kernal','Kernel','Nearest','Koefficient','C',NULL,NULL,'KNN Basics',1,0,'2026-06-05 17:57:11','2026-06-06 18:54:26'),(47,1,3,'Which of the following is a key characteristic of the KNN algorithm?','mcq','medium','13.50','It is a supervised learning algorithm that uses linear regression','It is an unsupervised learning algorithm that uses clustering','It is a supervised learning algorithm that uses instance-based learning','It is a reinforcement learning algorithm that uses decision trees','C',NULL,NULL,'KNN Characteristics',1,0,'2026-06-05 17:57:11','2026-06-06 18:54:26'),(48,1,3,'What is the primary goal of the KNN algorithm when classifying a new instance?','mcq','medium','13.50','To find the most complex decision boundary','To find the decision boundary that maximizes accuracy','To find the K most similar instances and predict the majority class','To find the instance with the highest probability of belonging to a class','C',NULL,NULL,'KNN Classification',1,0,'2026-06-05 17:57:11','2026-06-06 18:54:26'),(49,1,3,'Which distance metric is commonly used in KNN to measure the similarity between instances?','mcq','medium','13.50','Cosine similarity','Pearson correlation','Euclidean distance','Manhattan distance','C',NULL,NULL,'KNN Distance Metrics',1,0,'2026-06-05 17:57:11','2026-06-06 18:54:26'),(50,1,3,'What is the effect of increasing the value of K in the KNN algorithm?','mcq','medium','13.50','The algorithm becomes more sensitive to noise and outliers','The algorithm becomes less sensitive to noise and outliers','The algorithm becomes more computationally expensive','The algorithm becomes less accurate','B',NULL,NULL,'KNN Hyperparameters',1,0,'2026-06-05 17:57:11','2026-06-06 18:54:26'),(51,1,3,'What does GAN stand for in the context of artificial intelligence?','mcq','medium','1.00','Generative Adversarial Model','Generative Adversarial Network','General Adversarial Network','Generic Adversarial Network','B',NULL,NULL,'Introduction to GAN',1,0,'2026-06-05 17:59:17','2026-06-06 18:54:26'),(52,1,3,'Which of the following is a key characteristic of GANs?','mcq','medium','1.00','They are primarily used for supervised learning tasks','They consist of a single neural network','They are composed of two neural networks that compete with each other','They are only used for image classification tasks','C',NULL,NULL,'Key Characteristics of GAN',1,0,'2026-06-05 17:59:17','2026-06-06 18:54:26'),(53,1,3,'What is the primary function of the discriminator in a GAN?','mcq','medium','1.00','To generate new data samples','To evaluate the quality of generated data samples','To train the generator','To preprocess the input data','B',NULL,NULL,'GAN Components',1,0,'2026-06-05 17:59:17','2026-06-06 18:54:26'),(54,1,3,'What is the purpose of the generator in a GAN?','mcq','medium','1.00','To distinguish between real and fake data samples','To generate new data samples that resemble the real data','To train the discriminator','To evaluate the performance of the GAN','B',NULL,NULL,'GAN Components',1,0,'2026-06-05 17:59:17','2026-06-06 18:54:26'),(55,1,3,'What is a common application of GANs?','mcq','medium','1.00','Image classification','Natural language processing','Data augmentation and generation of synthetic data','Time series forecasting','C',NULL,NULL,'Applications of GAN',1,0,'2026-06-05 17:59:17','2026-06-06 18:54:26'),(56,1,3,'What is the primary purpose of using WebSockets in web development?','mcq','medium','1.00','To enable secure data transfer between client and server','To facilitate real-time, bi-directional communication between client and server','To improve the performance of HTTP requests and responses','To provide a mechanism for caching frequently accessed resources','B',NULL,NULL,'Introduction to WebSockets',1,0,'2026-06-06 18:40:59','2026-06-06 18:54:26'),(57,1,3,'How do WebSockets establish a connection between the client and server?','mcq','medium','1.00','Through a series of HTTP requests and responses','Using a separate TCP connection for each message','By upgrading an existing HTTP connection to a WebSocket connection','Via a third-party proxy server','C',NULL,NULL,'WebSocket Connection Establishment',1,0,'2026-06-06 18:40:59','2026-06-06 18:54:26'),(58,1,3,'What is the advantage of using WebSockets over traditional HTTP requests for real-time updates?','mcq','medium','1.00','Reduced latency due to fewer HTTP requests','Improved security through encryption and authentication','Increased scalability due to connection re-use','Simplified development through existing HTTP infrastructure','A',NULL,NULL,'WebSocket Advantages',1,0,'2026-06-06 18:40:59','2026-06-06 18:54:26'),(59,1,3,'How do WebSockets handle disconnections and reconnections?','mcq','medium','1.00','By automatically re-establishing the connection when the client comes back online','Through the use of heartbeat messages to detect disconnections','Using a connection timeout to detect disconnections and trigger reconnection attempts','By relying on the client to manually re-establish the connection','B',NULL,NULL,'WebSocket Connection Management',1,0,'2026-06-06 18:40:59','2026-06-06 18:54:26'),(60,1,3,'What is a common use case for WebSockets in modern web applications?','mcq','medium','1.00','Real-time gaming and interactive simulations','Streaming video and audio content','Collaborative document editing and live commenting','E-commerce transactions and payment processing','A',NULL,NULL,'WebSocket Use Cases',1,0,'2026-06-06 18:40:59','2026-06-06 18:54:26'),(61,1,3,'What is the primary goal of Artificial Intelligence (AI) research?','mcq','medium','12.00','To create machines that can perform tasks that typically require human intelligence','To develop algorithms for solving complex mathematical problems','To design and manufacture robots for industrial automation','To improve the efficiency of computer networks and databases','A',NULL,NULL,'Introduction to AI',1,0,'2026-06-06 18:55:42','2026-06-06 18:57:21'),(62,1,3,'Which of the following AI techniques is inspired by the structure and function of the human brain?','mcq','medium','12.00','Symbolic reasoning','Machine learning','Neural networks','Evolutionary computing','C',NULL,NULL,'AI techniques',1,0,'2026-06-06 18:55:42','2026-06-06 18:57:21'),(63,1,3,'What is the term for the ability of an AI system to learn from experience and improve its performance over time?','mcq','medium','12.00','Autonomy','Adaptability','Machine learning','Natural language processing','C',NULL,NULL,'AI capabilities',1,0,'2026-06-06 18:55:42','2026-06-06 18:57:21'),(64,1,3,'Which of the following applications of AI involves the use of computer vision and natural language processing to interpret and understand human behavior?','mcq','medium','12.00','Expert systems','Robotics','Human-computer interaction','Data mining','C',NULL,NULL,'AI applications',1,0,'2026-06-06 18:55:42','2026-06-06 18:57:21'),(65,1,3,'What is the term for the potential risks and challenges associated with the development and deployment of advanced AI systems, including job displacement and bias?','mcq','medium','12.00','AI winter','AI ethics','AI safety','AI governance','B',NULL,NULL,'AI ethics and governance',1,0,'2026-06-06 18:55:42','2026-06-06 18:57:21'),(66,1,3,'What is the primary function of the activation function in a deep learning neural network?','mcq','medium','10.00','To reduce the dimensionality of the input data','To introduce non-linearity into the model, enabling it to learn complex relationships','To increase the number of parameters in the model','To normalize the output of the model','B',NULL,NULL,'Deep Learning Basics',1,1,'2026-06-06 18:58:16','2026-06-06 18:58:16'),(67,1,3,'Which type of deep learning model is particularly well-suited for sequence-to-sequence tasks, such as machine translation?','mcq','medium','10.00','Convolutional Neural Network (CNN)','Recurrent Neural Network (RNN)','Autoencoder','Transformers','D',NULL,NULL,'Deep Learning Architectures',1,1,'2026-06-06 18:58:16','2026-06-06 18:58:16'),(68,1,3,'What is the purpose of batch normalization in deep learning models?','mcq','medium','10.00','To reduce overfitting by adding noise to the input data','To increase the learning rate, allowing the model to converge faster','To normalize the input data, reducing the effect of internal covariate shift','To regularize the model, preventing it from overfitting to the training data','C',NULL,NULL,'Deep Learning Techniques',1,1,'2026-06-06 18:58:16','2026-06-06 18:58:16'),(69,1,3,'Which deep learning technique is used to prevent overfitting by adding noise to the input data?','mcq','medium','10.00','Dropout','Batch normalization','Data augmentation','Regularization','C',NULL,NULL,'Deep Learning Techniques',1,1,'2026-06-06 18:58:16','2026-06-06 18:58:16'),(70,1,3,'What is the primary advantage of using transfer learning in deep learning applications?','mcq','medium','10.00','Reduced training time, as the model can leverage pre-trained weights','Improved model interpretability, as the pre-trained weights provide insight into the model\'s decision-making process','Increased model capacity, as the pre-trained weights provide a larger parameter space','Enhanced model robustness, as the pre-trained weights provide a more robust feature representation','A',NULL,NULL,'Deep Learning Applications',1,1,'2026-06-06 18:58:16','2026-06-06 18:58:16'),(71,1,3,'What is the primary difference between machine learning and traditional programming, in terms of the relationship between input data and output results?','mcq','hard','1.00','Machine learning uses explicit programming to determine output, while traditional programming relies on implicit pattern recognition','Machine learning relies on explicit programming to determine output, while traditional programming uses implicit pattern recognition','Machine learning uses statistical models to identify patterns in input data and make predictions, while traditional programming relies on explicit rules','Machine learning uses explicit rules to determine output, while traditional programming relies on statistical models to identify patterns','C',NULL,NULL,'Introduction to Machine Learning',1,1,'2026-06-06 19:44:01','2026-06-06 19:44:01'),(72,1,3,'How does the concept of overfitting relate to the trade-off between model complexity and generalizability in machine learning?','mcq','hard','1.00','Overfitting occurs when a model is too simple, resulting in poor performance on training data, and can be addressed by increasing model complexity','Overfitting occurs when a model is too complex, resulting in excellent performance on training data but poor generalizability to new data','Overfitting occurs when a model is too simple, resulting in poor performance on new data, and can be addressed by decreasing model complexity','Overfitting occurs when a model is too complex, resulting in poor performance on training data, and can be addressed by decreasing model complexity','B',NULL,NULL,'Machine Learning Model Evaluation',1,1,'2026-06-06 19:44:01','2026-06-06 19:44:01'),(73,1,3,'What is the role of regularization techniques, such as L1 and L2 regularization, in addressing the problem of overfitting in machine learning models?','mcq','hard','1.00','Regularization techniques reduce model complexity by adding noise to the training data, thereby preventing overfitting','Regularization techniques increase model complexity by adding more features, thereby improving generalizability','Regularization techniques reduce model complexity by penalizing large weights, thereby preventing overfitting','Regularization techniques increase model complexity by adding more layers, thereby improving performance on training data','C',NULL,NULL,'Machine Learning Model Optimization',1,1,'2026-06-06 19:44:01','2026-06-06 19:44:01'),(74,1,3,'How do ensemble methods, such as bagging and boosting, improve the performance and robustness of machine learning models?','mcq','hard','1.00','Ensemble methods combine multiple models to reduce variance, thereby improving performance, but increase bias, thereby reducing robustness','Ensemble methods combine multiple models to reduce bias, thereby improving performance, but increase variance, thereby reducing robustness','Ensemble methods combine multiple models to reduce variance, thereby improving performance, and reduce bias, thereby improving robustness','Ensemble methods combine multiple models to increase variance, thereby reducing performance, and increase bias, thereby reducing robustness','C',NULL,NULL,'Advanced Machine Learning Techniques',1,1,'2026-06-06 19:44:01','2026-06-06 19:44:01'),(75,1,3,'What is the relationship between the concept of explainability and the evaluation of machine learning models, in terms of understanding model decisions and outcomes?','mcq','hard','1.00','Explainability is not necessary for model evaluation, as long as the model performs well on test data','Explainability is necessary for model evaluation, as it provides insights into model decisions and outcomes, but is not related to model performance','Explainability is necessary for model evaluation, as it provides insights into model decisions and outcomes, and is closely related to model performance and reliability','Explainability is not relevant to model evaluation, as it is only useful for model development and debugging','C',NULL,NULL,'Machine Learning Model Interpretability',1,1,'2026-06-06 19:44:01','2026-06-06 19:44:01'),(76,1,3,'What does GAN stand for in the context of machine learning and artificial intelligence?','mcq','medium','1.00','General Adversarial Network','Generative Adversarial Model','Generalized Autoencoder Network','Generative Adversarial Network','D',NULL,NULL,'Introduction to GAN',1,1,'2026-06-06 19:45:44','2026-06-06 19:45:44'),(77,1,3,'Which of the following best describes the primary function of the generator in a GAN?','mcq','medium','1.00','To discriminate between real and generated data','To generate new data samples that resemble the training data','To preprocess the input data for the discriminator','To evaluate the performance of the discriminator','B',NULL,NULL,'GAN Components',1,1,'2026-06-06 19:45:44','2026-06-06 19:45:44'),(78,1,3,'What is the role of the discriminator in a GAN?','mcq','medium','1.00','To generate new data samples and improve the generator','To preprocess the input data and remove noise','To evaluate the generated data and provide feedback to the generator','To cluster similar data points together','C',NULL,NULL,'GAN Components',1,1,'2026-06-06 19:45:44','2026-06-06 19:45:44'),(79,1,3,'Which of the following is a common application of GANs?','mcq','medium','1.00','Image classification and object detection','Natural Language Processing and text generation','Data augmentation and generation of synthetic data','Time series forecasting and predictive modeling','C',NULL,NULL,'GAN Applications',1,1,'2026-06-06 19:45:44','2026-06-06 19:45:44'),(80,1,3,'What is the main challenge in training a GAN?','mcq','medium','1.00','Overfitting to the training data','Mode collapse and unstable training','Underfitting to the training data','High computational requirements','B',NULL,NULL,'GAN Challenges',1,1,'2026-06-06 19:45:44','2026-06-06 19:45:44');

/*Table structure for table `refresh_tokens` */

DROP TABLE IF EXISTS `refresh_tokens`;

CREATE TABLE `refresh_tokens` (
  `id` int(11) NOT NULL auto_increment,
  `user_id` int(11) NOT NULL,
  `token` varchar(500) NOT NULL,
  `expires_at` datetime NOT NULL,
  `is_revoked` tinyint(1) NOT NULL,
  `created_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `ix_refresh_tokens_token` (`token`),
  KEY `ix_refresh_tokens_id` (`id`),
  KEY `ix_refresh_tokens_user_id` (`user_id`),
  CONSTRAINT `refresh_tokens_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `refresh_tokens` */

insert  into `refresh_tokens`(`id`,`user_id`,`token`,`expires_at`,`is_revoked`,`created_at`) values (1,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTExODQ1OSwiaWF0IjoxNzgwNTEzNjU5LCJ0eXBlIjoicmVmcmVzaCJ9.zr9he9QPX-LLnbTSOKo-ezk0kXe9Zws30gxrKGQ5lvI','2026-06-10 19:07:39',0,'2026-06-03 19:07:39'),(2,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTExODkyMiwiaWF0IjoxNzgwNTE0MTIyLCJ0eXBlIjoicmVmcmVzaCJ9.U9hY89BRp11PwjgCbVOssj8O2hRTdrdnMbYOMB9fwz4','2026-06-10 19:15:22',0,'2026-06-03 19:15:22'),(3,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMTE5NDM5LCJpYXQiOjE3ODA1MTQ2MzksInR5cGUiOiJyZWZyZXNoIn0.6OLojQiXpGgEs0vOgGTr0_h6IDMobaVV2oQRL-yWqOU','2026-06-10 19:23:59',0,'2026-06-03 19:23:59'),(4,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODExMTk0ODcsImlhdCI6MTc4MDUxNDY4NywidHlwZSI6InJlZnJlc2gifQ.Vb81MpvKy2R11ni1co2SGmTEOx0VM0ulE6DrmAecGBA','2026-06-10 19:24:47',0,'2026-06-03 19:24:47'),(5,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMTE5NjYwLCJpYXQiOjE3ODA1MTQ4NjAsInR5cGUiOiJyZWZyZXNoIn0.s_0WMsv6BxeuG0DO-ToRL5oywM7vHXp82CRd-VpMbgo','2026-06-10 19:27:40',0,'2026-06-03 19:27:40'),(6,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTExOTY3NCwiaWF0IjoxNzgwNTE0ODc0LCJ0eXBlIjoicmVmcmVzaCJ9.5IsJ5itbbqetO1jbrSGHYs5xU481VoEcrrxOCKq-CIo','2026-06-10 19:27:54',0,'2026-06-03 19:27:54'),(7,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODExMTk3MTYsImlhdCI6MTc4MDUxNDkxNiwidHlwZSI6InJlZnJlc2gifQ.KkNrzzRQzJg7FDihDpsvk233dnhpB1JuGiW8ClWF6lE','2026-06-10 19:28:36',0,'2026-06-03 19:28:36'),(8,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTEyMDkzMywiaWF0IjoxNzgwNTE2MTMzLCJ0eXBlIjoicmVmcmVzaCJ9.z3Fcj7B_P1-kuOoaKw9ilpjcdic5r_62N46NLmrn6Xw','2026-06-10 19:48:53',0,'2026-06-03 19:48:53'),(9,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODExMjEwNTksImlhdCI6MTc4MDUxNjI1OSwidHlwZSI6InJlZnJlc2gifQ.t0a38Zn-dt60V2YajERa0B7YIBsu4OgZAxiGl5b9LW8','2026-06-10 19:50:59',0,'2026-06-03 19:50:59'),(10,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTE5NDgzOCwiaWF0IjoxNzgwNTkwMDM4LCJ0eXBlIjoicmVmcmVzaCJ9.SGTRFG1nRqaXSK1RDhO2jlgdYygs64my-Gxz-06PkI8','2026-06-11 16:20:38',0,'2026-06-04 16:20:38'),(11,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODExOTQ5MDYsImlhdCI6MTc4MDU5MDEwNiwidHlwZSI6InJlZnJlc2gifQ.n4VaVNUJmKWvu2I-rQu6pI9_upokz46Ks8kfmQ4Gmm4','2026-06-11 16:21:46',0,'2026-06-04 16:21:46'),(12,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMjAxMzMyLCJpYXQiOjE3ODA1OTY1MzIsInR5cGUiOiJyZWZyZXNoIn0.1YsBOPvbZPv9r_JG_RPGgE-QmCQCuegfjRwUJMBex8U','2026-06-11 18:08:52',0,'2026-06-04 18:08:52'),(13,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEyMDE0NDEsImlhdCI6MTc4MDU5NjY0MSwidHlwZSI6InJlZnJlc2gifQ.uRXY9_hDj6K61N1-oODAjVuHVDeLy6FeXE0feHWgNn8','2026-06-11 18:10:41',0,'2026-06-04 18:10:41'),(14,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTIwMTQ5NiwiaWF0IjoxNzgwNTk2Njk2LCJ0eXBlIjoicmVmcmVzaCJ9.Gd45O0p9Vi9AiF3Ra_hb7J4Ig6l5cdf2AyyGMSYAG3g','2026-06-11 18:11:36',0,'2026-06-04 18:11:36'),(15,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEyMDE1NzEsImlhdCI6MTc4MDU5Njc3MSwidHlwZSI6InJlZnJlc2gifQ.xL_joOb9nSNRYpLI7darikSONdBIEBOs6rSU7Us3IJk','2026-06-11 18:12:51',0,'2026-06-04 18:12:51'),(16,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMjAxNzA1LCJpYXQiOjE3ODA1OTY5MDUsInR5cGUiOiJyZWZyZXNoIn0.BTVCWkgvAUzZMbTsFh5ALfDmdqUE8KEUT8-JLFn9i94','2026-06-11 18:15:05',0,'2026-06-04 18:15:05'),(17,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEyMDI0MDMsImlhdCI6MTc4MDU5NzYwMywidHlwZSI6InJlZnJlc2gifQ.9NxABjiM5eud_Fv-7hT9w7tj_XtgTfJ998azJuS3Rqk','2026-06-11 18:26:43',0,'2026-06-04 18:26:43'),(18,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMjAyNDM3LCJpYXQiOjE3ODA1OTc2MzcsInR5cGUiOiJyZWZyZXNoIn0.KTfFm-Ey3wWoGlWhK8gggglgt9FNm3eZoUpry9EwGgA','2026-06-11 18:27:17',0,'2026-06-04 18:27:17'),(19,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEyMDMxOTcsImlhdCI6MTc4MDU5ODM5NywidHlwZSI6InJlZnJlc2gifQ.iM4r7YqBo2-bwejB7V20oASjak5TrFfGLmnAId_H5rs','2026-06-11 18:39:57',0,'2026-06-04 18:39:57'),(20,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMjAzNTExLCJpYXQiOjE3ODA1OTg3MTEsInR5cGUiOiJyZWZyZXNoIn0.Dp4D7KE4DUz2r0F7ArSoc3d07WilHchctlPbk378IIs','2026-06-11 18:45:11',0,'2026-06-04 18:45:11'),(21,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTIwMzYwNywiaWF0IjoxNzgwNTk4ODA3LCJ0eXBlIjoicmVmcmVzaCJ9.G8RLccW2U7aOlOmN-li_tv6bYGp66z9dIJC-AMMhNrM','2026-06-11 18:46:47',0,'2026-06-04 18:46:47'),(22,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTI4NjgxOCwiaWF0IjoxNzgwNjgyMDE4LCJ0eXBlIjoicmVmcmVzaCJ9.bOAQ6kgbG_SvgY6sWNmd0iSICo7LqyzjX_nB-uQmnWo','2026-06-12 17:53:38',0,'2026-06-05 17:53:38'),(23,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEyODY4NzMsImlhdCI6MTc4MDY4MjA3MywidHlwZSI6InJlZnJlc2gifQ.9s83SMRBzBINIvYP3q8DMiN1bPEJ9VvAV6xCiQ3m2Hc','2026-06-12 17:54:33',0,'2026-06-05 17:54:33'),(24,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMjg3MTg4LCJpYXQiOjE3ODA2ODIzODgsInR5cGUiOiJyZWZyZXNoIn0.d8dCQE-2i0OdQd2LtYAu4a9Cvn4n2yh1CJnReW9Cn1k','2026-06-12 17:59:48',0,'2026-06-05 17:59:48'),(25,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTI4NzQ1NywiaWF0IjoxNzgwNjgyNjU3LCJ0eXBlIjoicmVmcmVzaCJ9.yERm4yYZ0h1jvePLbN2wawslrdRgXlnrYT9Bhes9LQ4','2026-06-12 18:04:17',0,'2026-06-05 18:04:17'),(26,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTM3NTM1MiwiaWF0IjoxNzgwNzcwNTUyLCJ0eXBlIjoicmVmcmVzaCJ9.pcwO3-fFuyxdl_J36viTdIJ9ueJ74YD58zjgDCPwDZ4','2026-06-13 18:29:12',0,'2026-06-06 18:29:12'),(27,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEzNzU3NTUsImlhdCI6MTc4MDc3MDk1NSwidHlwZSI6InJlZnJlc2gifQ.g5sFgN6ktd1RIK_YLWYQRbsRhBottXmKYybxc52Azf4','2026-06-13 18:35:55',0,'2026-06-06 18:35:55'),(28,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMzc2MTA5LCJpYXQiOjE3ODA3NzEzMDksInR5cGUiOiJyZWZyZXNoIn0.q2sr4u2Ie5sFA0ML0DRqMinYx4fTGJe_gpqLrsAzXYk','2026-06-13 18:41:49',0,'2026-06-06 18:41:49'),(29,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEzNzY0MzYsImlhdCI6MTc4MDc3MTYzNiwidHlwZSI6InJlZnJlc2gifQ.kM4JdgL-0XDicfNZWVXVy0LQmUucjHud5cSQE9_SVMU','2026-06-13 18:47:16',0,'2026-06-06 18:47:16'),(30,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMzc2NDk5LCJpYXQiOjE3ODA3NzE2OTksInR5cGUiOiJyZWZyZXNoIn0.qnGDtvmNrqfHlcK7F-2TcnWF7ro_GAdBxFyBtlCUPhs','2026-06-13 18:48:19',0,'2026-06-06 18:48:19'),(31,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEzNzY3MTksImlhdCI6MTc4MDc3MTkxOSwidHlwZSI6InJlZnJlc2gifQ.0U0flpLh7tqbri7jQSIFhiJdIT5cZf0fdVTxO5Nut6o','2026-06-13 18:51:59',0,'2026-06-06 18:51:59'),(32,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMzc2OTkyLCJpYXQiOjE3ODA3NzIxOTIsInR5cGUiOiJyZWZyZXNoIn0.edNB8E5Bz5l6Zs-8c0gD2HTXp_pnEzEDDQ-Y6Umx3Mo','2026-06-13 18:56:32',0,'2026-06-06 18:56:32'),(33,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEzNzcwMjYsImlhdCI6MTc4MDc3MjIyNiwidHlwZSI6InJlZnJlc2gifQ.ch8bLPbhzkhQO8Dms6vOKJhNYSEtxLvpU9FR6-HxjmQ','2026-06-13 18:57:06',0,'2026-06-06 18:57:06'),(34,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMzc3MTE3LCJpYXQiOjE3ODA3NzIzMTcsInR5cGUiOiJyZWZyZXNoIn0.0hdBYa6mrUN9IdZ6SYXq0xGMe3Ml1KRLtZCKCPPzX9o','2026-06-13 18:58:37',0,'2026-06-06 18:58:37'),(35,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTM3OTQxOSwiaWF0IjoxNzgwNzc0NjE5LCJ0eXBlIjoicmVmcmVzaCJ9.CNgrjtdHi-AY3h-WhR_Os3pUW8_UK8KSygg_F1rpgQE','2026-06-13 19:36:59',0,'2026-06-06 19:36:59'),(36,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEzNzk0NjcsImlhdCI6MTc4MDc3NDY2NywidHlwZSI6InJlZnJlc2gifQ.a8N-BV4-zX6XNUbM_0PJe-9IuQeWwFyPzYOaOQADHNM','2026-06-13 19:37:47',0,'2026-06-06 19:37:47'),(37,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMzc5NDkwLCJpYXQiOjE3ODA3NzQ2OTAsInR5cGUiOiJyZWZyZXNoIn0.jt_yLZOjc0EqIm7AMI6GUskE0sSNcgLge7GMEfIMAnA','2026-06-13 19:38:10',0,'2026-06-06 19:38:10'),(38,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEzNzk4MDAsImlhdCI6MTc4MDc3NTAwMCwidHlwZSI6InJlZnJlc2gifQ.JThmB7cYuyBzJH0q4evHCwgRUBIt_e1lB5rU54NqKQ8','2026-06-13 19:43:20',0,'2026-06-06 19:43:20'),(39,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMzc5OTgwLCJpYXQiOjE3ODA3NzUxODAsInR5cGUiOiJyZWZyZXNoIn0.P9V7Dg72bfWk1Ahmtk1U4QruKeSbWi8rQiA31UiuR3c','2026-06-13 19:46:20',0,'2026-06-06 19:46:20'),(40,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTM4MDQ4NiwiaWF0IjoxNzgwNzc1Njg2LCJ0eXBlIjoicmVmcmVzaCJ9.CjfI92joLFrTwDLa_Mo6oSNKcaSo-Pg47G3Nz1EZsYo','2026-06-13 19:54:46',0,'2026-06-06 19:54:46'),(41,1,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwicm9sZSI6ImFkbWluIiwiZW1haWwiOiJhZG1pbkBleGFtcG9ydGFsLmNvbSIsImV4cCI6MTc4MTM4MDYyMiwiaWF0IjoxNzgwNzc1ODIyLCJ0eXBlIjoicmVmcmVzaCJ9.XOWKoipnASNflWZfni4gMRIReKUNJ40MWWDpoKwi8Y0','2026-06-13 19:57:02',0,'2026-06-06 19:57:02'),(42,3,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIzIiwicm9sZSI6InRlYWNoZXIiLCJlbWFpbCI6InJvc2hhbkBnbWFpbC5jb20iLCJleHAiOjE3ODEzODA2NzcsImlhdCI6MTc4MDc3NTg3NywidHlwZSI6InJlZnJlc2gifQ.-kpclpJqoBkC4IyWHbDbmh2C44t8TapBnA3HxMT1mWI','2026-06-13 19:57:57',0,'2026-06-06 19:57:57'),(43,2,'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwicm9sZSI6InN0dWRlbnQiLCJlbWFpbCI6ImFtaXRAZ21haWwuY29tIiwiZXhwIjoxNzgxMzgwNzIzLCJpYXQiOjE3ODA3NzU5MjMsInR5cGUiOiJyZWZyZXNoIn0.GVoXUE0khTjnh6bct-WOH1xDjm5_7w7AvgMaGIwcy94','2026-06-13 19:58:43',0,'2026-06-06 19:58:43');

/*Table structure for table `results` */

DROP TABLE IF EXISTS `results`;

CREATE TABLE `results` (
  `id` int(11) NOT NULL auto_increment,
  `attempt_id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `exam_id` int(11) NOT NULL,
  `total_marks` decimal(7,2) NOT NULL,
  `obtained_marks` decimal(7,2) NOT NULL,
  `mcq_marks` decimal(7,2) NOT NULL,
  `subjective_marks` decimal(7,2) NOT NULL,
  `negative_marks` decimal(7,2) NOT NULL,
  `percentage` decimal(5,2) NOT NULL,
  `grade` varchar(5) default NULL,
  `rank_in_exam` int(11) default NULL,
  `is_passed` tinyint(1) NOT NULL,
  `correct_answers` int(11) NOT NULL,
  `wrong_answers` int(11) NOT NULL,
  `unattempted` int(11) NOT NULL,
  `time_taken_seconds` int(11) default NULL,
  `ai_report_generated` tinyint(1) NOT NULL,
  `published` tinyint(1) NOT NULL,
  `created_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `attempt_id` (`attempt_id`),
  KEY `ix_results_id` (`id`),
  KEY `ix_results_student_id` (`student_id`),
  KEY `ix_results_exam_id` (`exam_id`),
  CONSTRAINT `results_ibfk_1` FOREIGN KEY (`attempt_id`) REFERENCES `attempts` (`id`) ON DELETE CASCADE,
  CONSTRAINT `results_ibfk_2` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `results_ibfk_3` FOREIGN KEY (`exam_id`) REFERENCES `exams` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `results` */

insert  into `results`(`id`,`attempt_id`,`student_id`,`exam_id`,`total_marks`,`obtained_marks`,`mcq_marks`,`subjective_marks`,`negative_marks`,`percentage`,`grade`,`rank_in_exam`,`is_passed`,`correct_answers`,`wrong_answers`,`unattempted`,`time_taken_seconds`,`ai_report_generated`,`published`,`created_at`) values (4,4,2,11,'100.00','0.00','0.00','0.00','0.00','0.00','F',NULL,0,0,5,0,1277,1,1,'2026-06-06 19:20:46'),(5,5,2,14,'100.00','0.00','0.00','0.00','0.00','0.00','F',NULL,0,0,5,0,56,0,1,'2026-06-06 19:47:34');

/*Table structure for table `student_profiles` */

DROP TABLE IF EXISTS `student_profiles`;

CREATE TABLE `student_profiles` (
  `id` int(11) NOT NULL auto_increment,
  `user_id` int(11) NOT NULL,
  `roll_number` varchar(50) NOT NULL,
  `course_id` int(11) NOT NULL,
  `semester` int(11) NOT NULL,
  `batch_year` int(11) NOT NULL,
  `date_of_birth` date default NULL,
  `address` text,
  `created_at` datetime NOT NULL,
  `updated_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `user_id` (`user_id`),
  UNIQUE KEY `ix_student_profiles_roll_number` (`roll_number`),
  KEY `ix_student_profiles_course_id` (`course_id`),
  KEY `ix_student_profiles_id` (`id`),
  CONSTRAINT `student_profiles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `student_profiles_ibfk_2` FOREIGN KEY (`course_id`) REFERENCES `courses` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `student_profiles` */

/*Table structure for table `subjects` */

DROP TABLE IF EXISTS `subjects`;

CREATE TABLE `subjects` (
  `id` int(11) NOT NULL auto_increment,
  `name` varchar(200) NOT NULL,
  `code` varchar(20) NOT NULL,
  `description` text,
  `course_id` int(11) NOT NULL,
  `semester` int(11) NOT NULL,
  `credits` int(11) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_by` int(11) NOT NULL,
  `created_at` datetime NOT NULL,
  `updated_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `ix_subjects_code` (`code`),
  KEY `created_by` (`created_by`),
  KEY `ix_subjects_course_id` (`course_id`),
  KEY `ix_subjects_id` (`id`),
  CONSTRAINT `subjects_ibfk_1` FOREIGN KEY (`course_id`) REFERENCES `courses` (`id`) ON DELETE CASCADE,
  CONSTRAINT `subjects_ibfk_2` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `subjects` */

insert  into `subjects`(`id`,`name`,`code`,`description`,`course_id`,`semester`,`credits`,`is_active`,`created_by`,`created_at`,`updated_at`) values (1,'science','MCA-201','learning ai',1,1,4,1,1,'2026-06-03 19:22:54','2026-06-03 19:22:54');

/*Table structure for table `teacher_profiles` */

DROP TABLE IF EXISTS `teacher_profiles`;

CREATE TABLE `teacher_profiles` (
  `id` int(11) NOT NULL auto_increment,
  `user_id` int(11) NOT NULL,
  `employee_id` varchar(50) NOT NULL,
  `department` varchar(150) default NULL,
  `qualification` varchar(200) default NULL,
  `specialization` varchar(200) default NULL,
  `joining_date` date default NULL,
  `created_at` datetime NOT NULL,
  `updated_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `user_id` (`user_id`),
  UNIQUE KEY `employee_id` (`employee_id`),
  KEY `ix_teacher_profiles_id` (`id`),
  CONSTRAINT `teacher_profiles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `teacher_profiles` */

/*Table structure for table `teacher_subjects` */

DROP TABLE IF EXISTS `teacher_subjects`;

CREATE TABLE `teacher_subjects` (
  `id` int(11) NOT NULL auto_increment,
  `teacher_id` int(11) NOT NULL,
  `subject_id` int(11) NOT NULL,
  `assigned_at` datetime NOT NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `uq_teacher_subject` (`teacher_id`,`subject_id`),
  KEY `subject_id` (`subject_id`),
  KEY `ix_teacher_subjects_id` (`id`),
  CONSTRAINT `teacher_subjects_ibfk_1` FOREIGN KEY (`teacher_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `teacher_subjects_ibfk_2` FOREIGN KEY (`subject_id`) REFERENCES `subjects` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `teacher_subjects` */

/*Table structure for table `users` */

DROP TABLE IF EXISTS `users`;

CREATE TABLE `users` (
  `id` int(11) NOT NULL auto_increment,
  `full_name` varchar(150) NOT NULL,
  `email` varchar(255) NOT NULL,
  `hashed_password` varchar(255) NOT NULL,
  `role` enum('admin','teacher','student') NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `is_verified` tinyint(1) NOT NULL,
  `profile_image` varchar(500) default NULL,
  `phone` varchar(20) default NULL,
  `created_at` datetime NOT NULL,
  `updated_at` datetime NOT NULL,
  `last_login` datetime default NULL,
  PRIMARY KEY  (`id`),
  UNIQUE KEY `ix_users_email` (`email`),
  KEY `ix_users_id` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `users` */

insert  into `users`(`id`,`full_name`,`email`,`hashed_password`,`role`,`is_active`,`is_verified`,`profile_image`,`phone`,`created_at`,`updated_at`,`last_login`) values (1,'System Administrator','admin@examportal.com','$2b$12$Uz12TY/8s7Rs.lU6xJyQauMM4J0mmVBJD5ejwg.ZBiFqLv35//D.C','admin',1,1,NULL,NULL,'2026-06-03 19:04:56','2026-06-06 19:57:02','2026-06-06 19:57:02'),(2,'amit','amit@gmail.com','$2b$12$9/UBC/3LrsOKLTLOQp3H8Oc4oxyZOyLjjgMsemjypTQ1sAMwY8SWe','student',1,0,NULL,NULL,'2026-06-03 19:20:25','2026-06-06 19:58:43','2026-06-06 19:58:43'),(3,'roshan','roshan@gmail.com','$2b$12$0RZb8vT4v6GcmyxQdidsVeCdgczzvkpH0XIoTb.y46HBXWICu3hTa','teacher',1,0,NULL,NULL,'2026-06-03 19:21:12','2026-06-06 19:57:57','2026-06-06 19:57:57');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
