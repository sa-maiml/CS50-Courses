-- 12. Titles of all movies in which both Jennifer Lawrence and Bradley Cooper starred
SELECT title
FROM movies
JOIN stars ON movies.id = stars.movie_id
JOIN people ON stars.person_id = people.id
WHERE name = 'Jennifer Lawrence'

intersect

select title
from movies
join stars on movies.id = stars.movie_id
join people on stars.person_id = people.id
where name = 'Bradley Cooper'
;
