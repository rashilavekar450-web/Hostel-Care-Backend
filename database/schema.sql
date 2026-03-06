-- Hostels table
CREATE TABLE IF NOT EXISTS Hostels(
    hostel_id INTEGER PRIMARY KEY AUTOINCREMENT,
    hostel_name TEXT UNIQUE
);

-- Students table
CREATE TABLE IF NOT EXISTS Students(
    student_id TEXT PRIMARY KEY,
    name TEXT,
    hostel_id INTEGER,
    room_number TEXT,
    FOREIGN KEY(hostel_id) REFERENCES Hostels(hostel_id)
);

-- Categories table
CREATE TABLE IF NOT EXISTS Categories(
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT UNIQUE
);

-- Complaint Status table
CREATE TABLE IF NOT EXISTS Status(
    status_id INTEGER PRIMARY KEY AUTOINCREMENT,
    status_name TEXT UNIQUE
);

-- Complaints table
CREATE TABLE IF NOT EXISTS Complaints(
    complaint_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT,
    category_id INTEGER,
    status_id INTEGER,
    description TEXT,
    date_submitted TEXT,

    FOREIGN KEY(student_id) REFERENCES Students(student_id),
    FOREIGN KEY(category_id) REFERENCES Categories(category_id),
    FOREIGN KEY(status_id) REFERENCES Status(status_id)
);


-- Insert hostels
INSERT INTO Hostels (hostel_name) VALUES
('Krishna'),
('Ganga'),
('Yamuna');

-- Insert complaint categories
INSERT INTO Categories (category_name) VALUES
('Electricity'),
('Plumbing'),
('Maintenance'),
('Internet');

-- Insert complaint status
INSERT INTO Status (status_name) VALUES
('Submitted'),
('In Progress'),
('Resolved');