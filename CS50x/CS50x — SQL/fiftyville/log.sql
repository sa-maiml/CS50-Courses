-- Keep a log of any SQL queries you execute as you solve the mystery.

-- Find out all tables in db
.tables

-- Look at the crime scene reports
select * from crime_scene_reports;

-- Find out the headers for crime scene reports
.schema crime_scene_reports

-- Look for crime scene reports during July 28, 2025 on Humphrey Street
select * from crime_scene_reports where year = 2025 and month = 7 and day = 28 and street = 'Humphrey Street';

-- Turns out, crime was at 10:15 AM.

-- Check headers for 'interviews' table
.schema interviews

-- Check the interviews with the witnesses on July 28, 2025
select * from interviews where year = 2025 and month = 7 and day = 28;

-- By the way, from now on I'll switch to all undercase because I hate caps lock.

-- Thief took earliest flight out of Fiftyville
-- Thief fled by car in the bakery plot (perhaps find the bakery plot footage?)
-- Thief called someone while fleeing
-- Thief took out money from an ATM machine before the robbery on Leggett Street withdrawing money

-- Two suspects: Robert and Patrick, who fled to Paris.

-- Listen to phone call at roughly 10:15 AM on July 28...
select * from phone_calls where year = 2025 and month = 7 and day = 28;

-- Find out what the numbers even mean
.schema phone_calls

-- No information gained

-- Check other tables in db
.tables

-- Look at the ATM transaction roughly at 10:15 AM on July 28...
select * from atm_transactions where year = 2025 and month = 7 and day = 28;

-- Specify transactions' details
select * from atm_transactions where year = 2025 and month = 7 and day = 28 and transaction_type = 'withdraw' and atm_location = 'Leggett Street';

-- No information gained

-- Check other sources of information
.tables
.schema flights
.schema airports
select * from airport where city = 'Fiftyville';

-- Fiftyville's airport's id is '8'.

select * from flights where year = 2025 and month = 7 and day = 28 and origin_airport_id = 8;

-- Thief most likely took flight id '6' because it is the earliest flight out of Fiftyville.

-- Look flight id '6' up.
.tables
.schema flights
select * from flights where year = 2025 and month = 7 and day = 28 and origin_airport_id = 8 and id = 6;

-- Thief landed in airport id '5'.

-- Look up airport id '5'
select * from airports where id = 5;

-- Thief flew to Dallas??

-- Check other information sources
.tables
.schema bakery_security_logs
select * from bakery_security_logs where year = 2025 and month = 7 and day = 25 and activity = 'exit';

-- No information gained.

-- Look up Robert and Patrick in the people db to clear the suspicions
select * from people where name = 'Robert';
select * from people where name = 'Patrick';

-- No matches??

-- Looked into the interviews again
select * from interviews where year = 2025 and month = 7 and day = 28;

-- Thief booked the earliest flight THE NEXT DAY (I did a mistake)
-- Accomplice of the Thief bought the flight ticket
-- Thief left within ten minutes of the robbery, so roughly at 10:25 AM

-- That's why you always read properly...Well, I can't do that after doing 2 hours of assignments...

select * from flights where year = 2025 and month = 7 and day = 29 and origin_airport_id = 8;

-- Flight 36 was the earliest flight.
-- Airport 4 was the destination airport.

-- Check out airport id 4
select * from airports where id = 4;

-- LaGuardia Airport in New York City as the destination airport !!!!!!

-- Finding the thief using all conditions he must satisfy
select name from people
where license_plate in (
    -- 1. Exited bakery 10:15 - 10:25 AM
    select license_plate from bakery_security_logs
    where year = 2025 and month = 7 and day = 28 and hour = 10 and minute between 15 and 25 and activity = 'exit'
)
and id in (
    -- 2. Withdrew cash on Leggett St
    select person_id from bank_accounts
    join atm_transactions on bank_accounts.account_number = atm_transactions.account_number
    where year = 2025 and month = 7 and day = 28 and atm_location = 'Leggett Street' and transaction_type = 'withdraw'
)
and phone_number in (
    -- 3. Made a call < 60 seconds
    select caller from phone_calls
    where year = 2025 and month = 7 and day = 28 and duration < 60
)
and passport_number in (
    -- 4. On the earliest flight out tomorrow (Flight 36)
    select passport_number from passengers where flight_id = 36
);

-- The thief is called 'Bruce'.

-- Running:
select name from people where phone_number = (
    select receiver from phone_calls
    where year = 2025 and month = 7 and day = 28 and duration < 60
    and caller = (select phone_number from people where name = 'Bruce')
);

-- This returns 'Robin', so Robin must be his accomplice.

-- Bad Batman and Robin who fled to New York City.
