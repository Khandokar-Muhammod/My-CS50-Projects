-- 5.sql: Titles and years of the Harry Potter movies in chronological order
SELECT title, year
FROM movies
WHERE title LIKE 'Harry Potter %'
ORDER BY year;
