-- 6. Average rating of movies in 2012
select avg(rating)
from movies
join ratings on movies.id = ratings.movie_id
where year = 2012
;
