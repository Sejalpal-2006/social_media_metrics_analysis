CREATE DATABASE Social_media_metrics;
Use Social_media_metrics;
CREATE TABLE social_metrics(
    id INT PRIMARY KEY AUTO_INCREMENT,
    metric_date DATE,
    platform VARCHAR(50),
    impressions INT,
    followers INT,
    clicks INT
);

INSERT INTO social_metrics
(metric_date, platform, impressions, followers, clicks)

WITH RECURSIVE dates AS (
    SELECT DATE('2025-01-01') AS metric_date, 0 AS day_no
    UNION ALL
    SELECT DATE_ADD(metric_date, INTERVAL 1 DAY), day_no + 1
    FROM dates
    WHERE day_no < 364
),

platforms AS (
    SELECT 'LinkedIn' AS platform, 5000 AS base_followers, 1200 AS base_impressions, 40 AS base_clicks
    UNION ALL
    SELECT 'Instagram', 8000, 2500, 80
    UNION ALL
    SELECT 'Facebook', 4200, 1600, 50
    UNION ALL
    SELECT 'YouTube', 3000, 2200, 70
    UNION ALL
    SELECT 'Twitter', 2700, 1400, 35
    UNION ALL
    SELECT 'Medium', 1000, 700, 20
)

SELECT
    d.metric_date,
    p.platform,
    p.base_impressions + FLOOR(RAND() * 300) + d.day_no * 3,
    p.base_followers + d.day_no * FLOOR(2 + RAND() * 10),
    p.base_clicks + FLOOR(RAND() * 20)

FROM dates d
CROSS JOIN platforms p;

TRUNCATE TABLE social_metrics;

SELECT *
FROM social_metrics;

SELECT *
FROM social_metrics
ORDER BY metric_date, platform;

Select platform,count(impressions) as total_impressions
from social_metrics
group by platform;

Select platform,count(clicks) as total_clicks
from social_metrics
group by platform;

select platform, AVG(followers) as avg_foll
from social_metrics
group by platform; 

select platform, max(impressions) as max_impressions
from social_metrics
group by platform;

select platform, max(clicks) as max_clicks
from social_metrics
group by platform;

