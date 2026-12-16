-- Keep private meeting notes out
-- Run each statement separately in a fresh development database.

CREATE TABLE unishop.rooms (id TEXT PRIMARY KEY, audience TEXT, body TEXT);

INSERT INTO unishop.rooms VALUES ('A', 'public', 'studio on floor two'), ('B', 'staff', 'studio key at desk'), ('C', 'public', 'lounge on floor one');

SELECT id, audience
FROM unishop.rooms
WHERE body LIKE '%studio%'
ORDER BY id;

SELECT id, body
FROM unishop.rooms
WHERE audience = 'public'
AND body LIKE '%studio%';
