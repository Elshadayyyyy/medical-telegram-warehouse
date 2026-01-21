select
    id,
    image_path,
    jsonb_array_elements(detections)->>'class' as object_name,
    (jsonb_array_elements(detections)->>'confidence')::float as confidence
from {{ source('raw', 'image_detections') }}
