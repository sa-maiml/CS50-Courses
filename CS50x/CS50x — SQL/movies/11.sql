-- 11. Titles of the five highest rated movies (in order) that Chadwick Boseman starred in, starting with the highest rated
select title
from movies
join ratings on movies.id = ratings.movie_id
join stars on movies.id = stars.movie_id
join people on stars.person_id = people.id
where name = 'Chadwick Boseman'
order by rating desc
limit 5
;
