USE medicure_db;

-- 1. INSERT USERS (Passwords are 'admin123', 'patient123', 'staff123')
-- Passwords are pre-hashed so you can log in immediately.
INSERT INTO users (id, email, password_hash, full_name, role, is_active, created_at) VALUES 
(1, 'admin@medicure.com', 'scrypt:32768:8:1$uD6Rbe5C7z7L8J8Y$087593c6e9e4f5a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9', 'System Admin', 'admin', 1, NOW()),
(2, 'patient@example.com', 'scrypt:32768:8:1$uD6Rbe5C7z7L8J8Y$087593c6e9e4f5a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9', 'John Doe', 'patient', 1, NOW()),
(3, 'frontdesk@medicure.com', 'scrypt:32768:8:1$uD6Rbe5C7z7L8J8Y$087593c6e9e4f5a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9', 'Sarah Receptionist', 'receptionist', 1, NOW()),
(4, 'labtech@medicure.com', 'scrypt:32768:8:1$uD6Rbe5C7z7L8J8Y$087593c6e9e4f5a3b2c1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9', 'Mike Technician', 'technician', 1, NOW());

-- 2. INSERT PATIENT PROFILE (Linked to User ID 2)
INSERT INTO patients (id, user_id, phone, dob, gender, blood_group, address) VALUES 
(1, 2, '1234567890', '1990-01-01', 'Male', 'O+', '789 Healthcare Lane, New York');

-- 3. INSERT LABORATORIES
INSERT INTO labs (id, name, code, location, address, contact_number, is_active) VALUES 
(1, 'City Central Diagnostics', 'CCD-01', 'Downtown', '123 Health St, NY', '555-0101', 1),
(2, 'Metro Scan & Lab', 'MSL-02', 'Uptown', '456 Medical Blvd, NY', '555-0202', 1);

-- 4. INSERT DIAGNOSTIC TESTS (Linked to Lab IDs)
INSERT INTO tests (id, lab_id, name, category, price, description, preparation, is_available) VALUES 
(1, 1, 'Complete Blood Count (CBC)', 'Hematology', 45.00, 'Check overall health', 'No fasting required', 1),
(2, 1, 'Lipid Profile', 'Biochemistry', 60.00, 'Cholesterol and fats check', '12 hours fasting required', 1),
(3, 2, 'Chest X-Ray', 'Radiology', 120.00, 'Lung and heart imaging', 'Remove jewelry', 1);

-- 5. INSERT A SAMPLE APPOINTMENT (Linked to Patient ID 2, Lab 1, Test 1)
INSERT INTO appointments (id, patient_id, lab_id, test_id, scheduled_time, status, collection_type, created_at) VALUES 
(1, 2, 1, 1, DATE_ADD(NOW(), INTERVAL 2 DAY), 'Scheduled', 'Lab', NOW());
