-- 9.sql: List names and birth years of people who starred in a 2004 movie, ordered by birth year
SELECT DISTINCT id, name
FROM people
WHERE id IN (
    SELECT person_id
    FROM stars
    WHERE movie_id IN (
        SELECT id
        FROM movies
        WHERE year = 2004
    )
)
ORDER BY birth;
