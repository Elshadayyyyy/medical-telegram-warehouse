select
    object_name,
    count(*) as appearances,
    avg(confidence) as avg_confidence
from {{ ref('stg_image_detections') }}
group by object_name

with detections as (
    select
        id as detection_id,
        image_path,
        class,
        confidence
    from raw.image_detections

),
messages as (
    select
        message_id,
        image_path as msg_image_path,
        channel_name,
        message_date
    from raw.telegram_messages
    where has_media = true
)
select
    d.detection_id,
    m.message_id,
    m.channel_name,
    m.message_date,
    d.image_path,
    d.class,
    d.confidence,
    case
        when d.class = 'person' then 'promotional'
        when d.class in ('bottle','container') then 'product_display'
        else 'other'
    end as image_category
from detections d
left join messages m
on d.image_path = m.msg_image_path

