CREATE TABLE IF NOT EXISTS "user" (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);

INSERT INTO "user" (name)
SELECT v.name
FROM (VALUES
    ('Nguyen Van A'),
    ('Tran Thi B'),
    ('Le Van C')
) AS v(name)
WHERE NOT EXISTS (SELECT 1 FROM "user");
