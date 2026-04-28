PRODUCT REQUIREMENTS DOCUMENT (PRD)
Product Name
GDF Talk – Cohort-Based Chat Application

1. Overview
GDF Talk is a web-based real-time chat application designed for a cohort-based software engineering fellowship. The platform enables structured, secure, and scalable communication between students, mentors, and administrators within and across cohorts.
This system will serve both as:
A production communication tool for the fellowship
A hands-on engineering project for backend trainee
2.  Objectives
Primary Objectives
Enable real-time communication across cohorts and teams
Provide structured channels for organized discussions
Support direct messaging between users
Allow admin-level moderation and control
Secondary Objectives
Teach real-world backend system design
Enable team collaboration using GitHub workflows
Build a scalable system reusable across future cohorts
3. Stakeholders
Fellowship Program Managers
Backend Engineering Instructor (You)
Students (Developers & Users)
Mentors
Future Cohorts
4.  User Roles
4.1 Student
Join cohort and channels
Send/receive messages
Participate in discussions
4.2 Mentor
Guide students
Participate in channels
Monitor discussions
4.3 Admin
Create/manage cohorts
Manage users
Moderate conversations
5. Problem Statement
Existing communication tools (e.g., WhatsApp, Slack) lack:
Cohort-specific structuring
Custom control for training workflows
Learning transparency for backend engineers
A dedicated system is needed to:
Centralize communication
Improve organization
Serve as a real-world engineering system
6. Scope
In Scope
Web-based chat system
Real-time messaging
Cohort and channel structure
Admin management tools
Out of Scope (for v1)
Mobile application
Voice/video calls
Third-party integrations (e.g., Google Drive, GitHub notifications)

7. Features & Requirements
7.1 Authentication & Authorization
Description
Secure user authentication and role-based access control.
Requirements
User registration
Login/logout
JWT-based authentication
Role assignment (Student, Mentor, Admin)
Password hashing & security
7.2 User Management
Description
Manage user identity and presence.
Requirements
User profile (name, email, avatar)
Online/offline status
Last seen timestamp
Profile update
7.3 Cohort Management
Description
Organize users into structured cohorts.
Requirements
Create cohort
Assign users to cohort
View cohort members
Cohort-specific access control
7.4 Channel System
Description
Structured communication spaces within cohorts.
Requirements
Create channels
Channel types:
Public (all cohort members)
Private (restricted access)
Team channels
Join/leave channels
List channels per cohort
7.5 Messaging System
Description
Core communication functionality.
Requirements
Send messages
Edit messages
Delete messages
Reply to messages
Timestamp messages
Message history
7.6 Real-Time Communication
Description
Instant message delivery.
Requirements
WebSocket-based messaging
Real-time message updates
Typing indicators
Delivery status (sent/delivered)
7.7 Direct Messaging (DM)
Description
Private one-on-one communication.
Requirements
Start conversation between two users
Send/receive private messages
View conversation history
7.8 Notifications
Description
Alert users of important activities.
Requirements
New message notifications
Mention system (@username)
Unread message indicators

7.9 File Sharing
Description
Support file attachments in messages.
Requirements
Upload files (images, PDFs, etc.)
Attach files to messages
Download/view files
7.10 Search Functionality
Description
Quickly find users and messages.
Requirements
Search users
Search messages within channels
Filter by date/user
7.11 Admin Panel
Description
System control and moderation.
Requirements
Manage users (create, deactivate, ban)
Manage cohorts and channels
Delete inappropriate messages
Monitor activity
8. Non-Functional Requirements
Performance
Message delivery latency < 1 second
Efficient handling of concurrent users
Scalability
Support multiple cohorts
Handle increasing user base
Security
Encrypted authentication
Secure file uploads
Role-based access control
Reliability
High uptime
Data consistency
Maintainability
Clean architecture
Modular codebase
9.  System Architecture (High-Level)
Backend Components
REST API (Django REST Framework)
WebSocket server (Django Channels)
Database (PostgreSQL)
Cache & message broker (Redis)
10. 📊 Data Entities (High-Level)
User
Profile
Cohort
Channel
Message
DirectMessage
Notification
File
11.  User Flow (Simplified)
User registers/logs in
User is assigned to a cohort
User joins channels
User sends/receives messages in real-time
User receives notifications
Admin manages system
12.  Success Metrics
Active daily users
Number of messages sent
Message delivery speed
System uptime
Adoption across cohorts
13. Risks & Challenges
Real-time system complexity
WebSocket scaling
Concurrency issues
File storage handling


