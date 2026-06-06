ALTER TABLE tasks ADD COLUMN owner TEXT;
ALTER TABLE tasks ADD COLUMN priority INTEGER NOT NULL DEFAULT 0;
ALTER TABLE tasks ADD COLUMN due_date TEXT;

CREATE INDEX idx_tasks_owner ON tasks(owner);
CREATE INDEX idx_tasks_priority ON tasks(priority);

UPDATE tasks SET priority = 1 WHERE done = 0;
