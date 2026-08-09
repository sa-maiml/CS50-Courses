-- 8. Names of people who starred in Toy Story
select name
from people
join stars on people.id = stars.person_id
where movie_id = (
  select id
  from movies
  where title like '%Toy Story%'
)
;
