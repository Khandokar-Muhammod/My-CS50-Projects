-- 2010 movies and their ratings, ordered by rating (desc) then title (asc)
SELECT title, rating FROM movies
JOIN ratings ON movies.id = ratings.movie_id
WHERE year = 2010
ORDER BY rating DESC, title;
