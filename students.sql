BEGIN TRANSACTION;

-- Create the students table with required attributes and constraints
DROP TABLE IF EXISTS students;
CREATE TABLE students (
    id TEXT PRIMARY KEY NOT NULL, -- Format: 2024-XXX
    first_name TEXT NOT NULL,
    middle_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    gender TEXT NOT NULL,
    birthdate TEXT NOT NULL, -- Format: MM/DD/YYYY
    place_of_birth TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    contact_number TEXT NOT NULL, -- Format: +639 or 09
    section TEXT NOT NULL, -- Dahlia, Kamia, Rosal, or Sampaguita
    league_color TEXT NOT NULL -- Red, Yellow, Green, or Blue
);

-- Insert 10 international student records (2024 Series)
INSERT INTO students VALUES ('2024-001', 'Kristina Isabella', 'C.', 'Sur', 'Female', '01/01/2012', 'Cagayan de Oro', 'ella@email.com', '09123456789', 'Sampaguita', 'Blue');
INSERT INTO students VALUES ('2024-002', 'Alexander', 'J.', 'Smith', 'Male', '05/12/2011', 'London', 'alex.smith@email.com', '09171234567', 'Sampaguita', 'Red');
INSERT INTO students VALUES ('2024-003', 'Elena', 'M.', 'Petrova', 'Female', '08/22/2011', 'Moscow', 'elena.p@email.com', '09187654321', 'Sampaguita', 'Yellow');
INSERT INTO students VALUES ('2024-004', 'Hiroshi', 'K.', 'Tanaka', 'Male', '11/30/2011', 'Tokyo', 'hiroshi.t@email.com', '09159876543', 'Dahlia', 'Green');
INSERT INTO students VALUES ('2024-005', 'Amara', 'L.', 'Okonkwo', 'Female', '02/14/2012', 'Lagos', 'amara.o@email.com', '09223334444', 'Kamia', 'Blue');
INSERT INTO students VALUES ('2024-006', 'Sebastian', 'V.', 'Gomez', 'Male', '06/19/2011', 'Madrid', 'sebastian.g@email.com', '09334445555', 'Rosal', 'Red');
INSERT INTO students VALUES ('2024-007', 'Chloe', 'R.', 'Lefebvre', 'Female', '03/19/2012', 'Paris', 'chloe.l@email.com', '09445556666', 'Dahlia', 'Yellow');
INSERT INTO students VALUES ('2024-008', 'Liam', 'S.', 'O''Connor', 'Male', '11/30/2011', 'Dublin', 'liam.oc@email.com', '09556667777', 'Kamia', 'Green');
INSERT INTO students VALUES ('2024-009', 'Anya', 'T.', 'Singh', 'Female', '01/06/2012', 'New Delhi', 'anya.s@email.com', '09667778888', 'Rosal', 'Blue');
INSERT INTO students VALUES ('2024-010', 'Lucas', 'P.', 'Mueller', 'Male', '03/22/2011', 'Berlin', 'lucas.m@email.com', '09778889999', 'Sampaguita', 'Red');

COMMIT;-- Finalized by lmdm
